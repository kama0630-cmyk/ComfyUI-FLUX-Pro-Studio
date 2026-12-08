#!/usr/bin/env python3
"""Optional & shared encoder/utility model downloader for ComfyUI-FLUX-Pro-Studio.

Downloads:
  - encoders  : Shared FLUX.1 text encoders (clip_l, t5xxl_fp8) and FLUX VAE (ae.safetensors)
  - speed_lora: Optional ByteDance 8-step speed LoRA (Hyper-FLUX.1-dev-8steps-lora)
  - detailers : Optional Zone 4 detailer core & community models (SAM ViT-B, face, eyes, hands, feet)
  - upscaler  : Optional Zone 5 2x base upscaler (RealESRGAN_x2)

Zero third-party checkpoints or LoRAs are bundled or promoted. Select any FLUX.1
diffusion model (.safetensors or .gguf) you prefer in Zone 1.
"""

from __future__ import annotations

import argparse
import pathlib
import sys
import urllib.request
from dataclasses import dataclass


@dataclass(frozen=True)
class ModelSpec:
    key: str
    group: str
    rel_path: str
    url: str
    description: str


MODELS: list[ModelSpec] = [
    # Group: encoders (Shared FLUX.1 Text Encoders & VAE)
    ModelSpec(
        key="clip_l",
        group="encoders",
        rel_path="clip/clip_l.safetensors",
        url="https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/clip_l.safetensors",
        description="FLUX.1 CLIP-L text encoder (Zone 1 DualCLIPLoader)",
    ),
    ModelSpec(
        key="t5xxl_fp8",
        group="encoders",
        rel_path="clip/t5xxl_fp8_e4m3fn.safetensors",
        url="https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp8_e4m3fn.safetensors",
        description="FLUX.1 T5-XXL FP8 text encoder (Zone 1 DualCLIPLoader)",
    ),
    ModelSpec(
        key="flux_ae",
        group="encoders",
        rel_path="vae/ae.safetensors",
        url="https://huggingface.co/Comfy-Org/Lumina_Image_2.0_Repackaged/resolve/main/split_files/vae/ae.safetensors",
        description="FLUX.1 16-channel AutoEncoder VAE (Zone 1 VAELoader)",
    ),
    # Group: speed_lora (Optional 8-Step Speed LoRA)
    ModelSpec(
        key="hyper_flux_8step",
        group="speed_lora",
        rel_path="loras/flux/Hyper-FLUX.1-dev-8steps-lora.safetensors",
        url="https://huggingface.co/ByteDance/Hyper-SD/resolve/main/Hyper-FLUX.1-dev-8steps-lora.safetensors",
        description="ByteDance Hyper-FLUX.1-dev 8-step speed LoRA (Zone 1 Power Lora Loader)",
    ),
    # Group: detailers (Zone 4 Optional Selective Detailers)
    ModelSpec(
        key="sam_vit_b",
        group="detailers",
        rel_path="sams/sam_vit_b_01ec64.pth",
        url="https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth",
        description="Meta SAM ViT-B segmenter (seamless contour masking in Zone 1)",
    ),
    ModelSpec(
        key="face_yolov8m",
        group="detailers",
        rel_path="ultralytics/bbox/face_yolov8m.pt",
        url="https://huggingface.co/Bingsu/adetailer/resolve/main/face_yolov8m.pt",
        description="YOLOv8m face detector (Zone 4-1 Face Detailer)",
    ),
    ModelSpec(
        key="eyeful_v2_paired",
        group="detailers",
        rel_path="ultralytics/bbox/Eyeful_v2-Paired.pt",
        url="https://huggingface.co/ashllay/YOLO_Models/resolve/main/bbox/Eyeful_v2-Paired.pt",
        description="Eyeful v2 Paired eye/iris detector (Zone 4-2 Eyes Detailer)",
    ),
    ModelSpec(
        key="hand_yolov8s",
        group="detailers",
        rel_path="ultralytics/bbox/hand_yolov8s.pt",
        url="https://huggingface.co/Bingsu/adetailer/resolve/main/hand_yolov8s.pt",
        description="YOLOv8s hand detector (Zone 4-3 Hands Detailer)",
    ),
    ModelSpec(
        key="foot_yolov8x",
        group="detailers",
        rel_path="ultralytics/bbox/foot-yolov8x-v20.pt",
        url="https://huggingface.co/vladmandic/yolo-detailers/resolve/main/foot-yolov8x-v20.pt",
        description="YOLOv8x foot detector (Zone 4-4 Feet Detailer)",
    ),
    # Group: upscaler (Zone 5 Optional Refiner)
    ModelSpec(
        key="realesrgan_x2",
        group="upscaler",
        rel_path="upscale_models/RealESRGAN_x2.pth",
        url="https://huggingface.co/ai-forever/Real-ESRGAN/resolve/main/RealESRGAN_x2.pth",
        description="RealESRGAN 2x upscaler base (Zone 5 Full-Frame Refiner)",
    ),
]

SPECIALIZED_DETECTOR_NOTE = (
    "Note on Zone 4-5 (Optional Custom YOLO Detailer):\n"
    "  Zone 4-5 is an optional custom slot bypassed by default. Drop any preferred\n"
    "  YOLO bbox detector into models/ultralytics/bbox/ and select it in [4-5a]."
)


def detect_models_dir() -> pathlib.Path:
    """Resolve ComfyUI/models relative to ComfyUI/custom_nodes/ComfyUI-FLUX-Pro-Studio."""
    here = pathlib.Path(__file__).resolve()
    candidates = [
        here.parents[2] / "models",
        here.parent / "models",
        pathlib.Path.cwd() / "models",
    ]
    for cand in candidates:
        if cand.is_dir():
            return cand
    return here.parents[2] / "models"


def format_bytes(num_bytes: int) -> str:
    units = ("B", "KB", "MB", "GB")
    size = float(num_bytes)
    for unit in units:
        if size < 1024.0 or unit == units[-1]:
            return f"{size:.1f} {unit}"
        size /= 1024.0
    return f"{num_bytes} B"


def download_file(spec: ModelSpec, models_dir: pathlib.Path, force: bool = False) -> None:
    dest = models_dir / spec.rel_path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and not force:
        print(f"[SKIP] {spec.key}: already exists at {dest}")
        return

    tmp_path = dest.with_name(dest.name + ".part")
    print(f"[DOWN] {spec.key} -> {dest}")
    print(f"       URL: {spec.url}")

    req = urllib.request.Request(spec.url, headers={"User-Agent": "ComfyUI-FLUX-Pro-Studio/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp, tmp_path.open("wb") as out_f:
            total = int(resp.headers.get("Content-Length") or 0)
            downloaded = 0
            chunk_size = 1024 * 256
            while True:
                chunk = resp.read(chunk_size)
                if not chunk:
                    break
                out_f.write(chunk)
                downloaded += len(chunk)
                if total > 0:
                    pct = (downloaded / total) * 100.0
                    print(
                        f"\r       {pct:5.1f}% ({format_bytes(downloaded)} / {format_bytes(total)})",
                        end="",
                        flush=True,
                    )
                else:
                    print(f"\r       {format_bytes(downloaded)}", end="", flush=True)
        print()
        tmp_path.replace(dest)
        print(f"[DONE] Saved {dest}")
    except Exception as exc:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        print(f"\n[FAIL] {spec.key}: {exc}", file=sys.stderr)
        raise


def print_catalog(models_dir: pathlib.Path) -> None:
    print(f"Target models directory: {models_dir}\n")
    current_group = None
    for m in MODELS:
        if m.group != current_group:
            current_group = m.group
            print(f"[{current_group.upper()}]")
        exists = (models_dir / m.rel_path).exists()
        status = "INSTALLED" if exists else "missing"
        print(f"  - {m.key:16s} [{status:9s}] -> {m.rel_path}")
        print(f"    {m.description}")
        print(f"    {m.url}")
    print("\n" + SPECIALIZED_DETECTOR_NOTE)


def interactive_select(models_dir: pathlib.Path, force: bool) -> int:
    print("=== FLUX Pro Studio — Optional & Shared Model Downloader ===")
    print(f"Models directory: {models_dir}\n")
    print("Choose a group to download:")
    print("  1. encoders   — Shared FLUX.1 CLIP-L, T5-XXL FP8, and 16-ch VAE (ae.safetensors)")
    print("  2. speed_lora — Optional ByteDance 8-step speed LoRA (Hyper-FLUX)")
    print("  3. detailers  — Zone 4 Detailers (SAM ViT-B, face, eyes, hands, feet)")
    print("  4. upscaler   — Zone 5 Full-Frame Refiner (RealESRGAN_x2)")
    print("  5. all        — Download all 10 models above")
    print("  6. list       — Show status & URLs only")
    print("  0. exit\n")

    choice = input("Enter choice [0-6]: ").strip()
    mapping = {
        "1": "encoders",
        "2": "speed_lora",
        "3": "detailers",
        "4": "upscaler",
        "5": "all",
    }
    if choice == "0" or not choice:
        return 0
    if choice == "6":
        print_catalog(models_dir)
        return 0
    if choice not in mapping:
        print(f"Invalid selection: {choice}", file=sys.stderr)
        return 1

    group = mapping[choice]
    selected = MODELS if group == "all" else [m for m in MODELS if m.group == group]
    for spec in selected:
        download_file(spec, models_dir, force=force)
    print("\n" + SPECIALIZED_DETECTOR_NOTE)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Download shared FLUX.1 encoders/VAE and optional Detailer/Upscaler models for ComfyUI-FLUX-Pro-Studio."
    )
    parser.add_argument(
        "--models-dir",
        type=pathlib.Path,
        default=None,
        help="Path to ComfyUI/models directory (auto-detected by default).",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all models, target paths, URLs, and local status without downloading.",
    )
    parser.add_argument(
        "--group",
        choices=["encoders", "speed_lora", "detailers", "upscaler", "all"],
        default=None,
        help="Download all models in the specified group.",
    )
    parser.add_argument(
        "--item",
        action="append",
        choices=[m.key for m in MODELS],
        default=None,
        help="Download specific model key(s). Can be repeated.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Re-download even if the target file already exists.",
    )
    args = parser.parse_args(argv)

    models_dir = args.models_dir.resolve() if args.models_dir else detect_models_dir()

    if args.list:
        print_catalog(models_dir)
        return 0

    if not args.group and not args.item:
        return interactive_select(models_dir, force=args.force)

    targets: list[ModelSpec] = []
    if args.group:
        if args.group == "all":
            targets.extend(MODELS)
        else:
            targets.extend(m for m in MODELS if m.group == args.group)
    if args.item:
        by_key = {m.key: m for m in MODELS}
        for k in args.item:
            if by_key[k] not in targets:
                targets.append(by_key[k])

    for spec in targets:
        download_file(spec, models_dir, force=args.force)
    print("\n" + SPECIALIZED_DETECTOR_NOTE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
