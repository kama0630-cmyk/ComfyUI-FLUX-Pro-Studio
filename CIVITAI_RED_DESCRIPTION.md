# FLUX Pro Studio — Zero-Error 4-Stage Fast Preview & Polish + Flow-Matching Detail Daemon

> **v1.0.1 Release** — Works on **any FLUX.1-capable GPU** (**12GB+ VRAM recommended**; FP8 / GGUF Q4–Q8 supported on 8GB–12GB+ cards). Includes both **`.safetensors` (`FLUX_Pro_Studio.json`)** and **`GGUF` (`FLUX_Pro_Studio_GGUF.json`)** editions, with `Zone 2-B` (`LoadImage` + `VAEEncode` + `VAEEncodeForInpaint`) and all optional detailers and upscalers **bypassed by default** so a first-time Pure T2I run works with zero validation errors — even without `example.png`.  
> **Verification Environment:** Tested and verified on **NVIDIA RTX 3080 Ti (12GB VRAM)**.

![FLUX Pro Studio](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/main/assets/banner_flux_pro_studio.png)

---

## Visual Quick-Start (Zero-Error Setup in 3 Clicks)

Select **any FLUX.1 model** (`.safetensors` or `.gguf`), install the custom node pack via ComfyUI-Manager / Registry or GitHub, load [`FLUX_Pro_Studio.json`](https://github.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/blob/main/workflows/FLUX_Pro_Studio.json) (or [`FLUX_Pro_Studio_GGUF.json`](https://github.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/blob/main/workflows/FLUX_Pro_Studio_GGUF.json)), and click **Queue Prompt**:

![Visual Quick-Start Cheat Sheet](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/main/assets/showcase_3_visual_quickstart.png)

* **No specific FLUX checkpoint or LoRA promoted or required** — `Power Lora Loader` ships empty (0 missing-LoRA errors).
* **Zero collision with `ComfyUI-Krea2-Studio-Pack` or `ComfyUI-SDXL-Pro-Studio`** — all 7 custom nodes use independent `FluxStudio*` class IDs.
* **Built-in VRAM cleanup & SageAttention safe fallback** — no `ComfyUI-Easy-Use` required, and systems without `sageattention` never crash.

---

## Key Features

### 1. Step A (WHICH) vs. Step B (WHEN) — 4-Stage Fast Preview & Selective Polish
* **Step A · `WHICH` Tools (`Fast Groups Bypasser`)**: Toggle `Zone 2-B` (External Image / I2I / Inpaint), `Zone 4-0..4-5` (SAM / Face / Eyes / Hands / Feet / Optional NSFW Anatomy & Custom YOLO), or `Zone 5` (1.5x Refiner) ON together with their loaders in 1 click. All optional loaders start bypassed.
* **Step B · `WHEN` to Run (`FluxStudioPreviewPolishSwitch`)**:
  1. **`1: [Fast Preview] Draft Roll`** — Runs Stage 1 sampling only (`20 steps`, `CFG 1.0`, `euler / simple`, `FluxGuidance 3.5`, `FLUX Detail Daemon`), caches the draft in RAM, and blocks downstream detailers & disk saving so `output/` stays clean.
  2. **`2: [Instant Save]`** — Skips Stage 1 sampling and detailers in `0.00s` and saves the RAM-cached draft immediately.
  3. **`3: [Polish & Save]`** — `0.00s` skips Stage 1 and runs **only** the `Zone 4-0..4-5` Detailers or `Zone 5` 1.5x Full-Frame Refiner + Quality Master Finisher you toggled ON in Step A.
  4. **`4: [External Image]`** — Toggle `Zone 2-B` **ON** in Step A, load an external image in `LoadImage`, equip desired detailers, and run.

> **Zone 4-5 (Optional NSFW Anatomy / Custom Detailer):** Ships bypassed as a clean custom slot so first runs never error. To refine specialized anatomy or custom targets, drop your preferred YOLO bbox model into `models/ultralytics/bbox/`, select it in Zone 4-5's detector node, and toggle `Zone 4-5` ON.
>
> **Optional 8-Step Speed / Turbo LoRA Tip:** The workflow ships at **20 steps** (`CFG 1.0`, `euler / simple`) so it works cleanly with any standard FLUX.1 model out of the box. For ~2.5x faster draft previews, drop any FLUX 8-step distillation/turbo LoRA into Zone 1 `Power Lora Loader` (follow that LoRA's recommended strength — typically `0.125–0.15` for Hyper-style LoRAs to avoid over-saturation) and lower Zone 3 `KSampler` (and Zone 5 `UltimateSDUpscale`) to **8 steps**.

![Stage 1 Draft vs Stage 3 Polish Proof](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/main/assets/showcase_1_preview_vs_polish.png)

### 2. Native FLUX.1 Controls & Flow-Matching Detail Daemon
* **`FluxGuidance` + `FluxStudioDetailDaemonPatcher`**: Shapes mid-step Flow-Matching sigmas (`0..1` space) on Stage 1 only to bring out skin pores, fabric weave, and depth with `0.00s` overhead and `0 MB` extra VRAM — without over-sharpening downstream Zone 4/5 passes.
* **16-Channel Resolution Presets + T2I / I2I / Inpaint**: 13 aspect ratios + custom dimensions + lazy mode switching.

![FluxGuidance x Detail Daemon Real-Render Comparison](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/main/assets/showcase_2_guidance_and_daemon.png)

---

## Installation

### Option 1 — ComfyUI-Manager / Comfy Registry (1-Click, Recommended)
* **ComfyUI-Manager**: Search for **`FLUX Pro Studio`** (or click **`Install Missing Custom Nodes`** after dropping either workflow JSON onto ComfyUI).
* **Comfy CLI**: `comfy node install flux-pro-studio`

### Option 2 — Manual `git clone`
1. **Install This Custom Node Pack (Required)**:  
   https://github.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio
   ```bash
   cd ComfyUI/custom_nodes
   git clone https://github.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio.git
   cd ComfyUI-FLUX-Pro-Studio
   pip install -r requirements.txt
   ```
2. **Community Node Packs (via ComfyUI Manager)**:
   * **Required**: `rgthree-comfy`
   * **Optional (only if enabling Zone 4/5 or GGUF)**: `ComfyUI-Impact-Pack` + `ComfyUI-Impact-Subpack` (Zone 4), `ComfyUI_UltimateSDUpscale` (Zone 5), `ComfyUI-KJNodes` (SageAttention, bypassed by default), `ComfyUI-GGUF` (only for `FLUX_Pro_Studio_GGUF.json`)

---

## Shared Encoders & Optional Models (1-Command Downloader on GitHub)

Grab `download_optional_models.py` from the GitHub repository to fetch shared FLUX encoders (`clip_l`, `t5xxl_fp8`, `ae.safetensors`) or optional Zone 4 / Zone 5 models:

```bash
python download_optional_models.py --group encoders
python download_optional_models.py --group detailers
python download_optional_models.py --group upscaler
# Or interactive menu:
python download_optional_models.py
```

---

## Credits & Attribution
Integrated workflow rig and controller nodes built upon open-source work by **Black Forest Labs** (FLUX.1 & VAE), **comfyanonymous** (ComfyUI & text encoders), **city96** (`ComfyUI-GGUF`), **rgthree**, **ltdrdata**, **kijai**, **ssitu**, **xinntao / ai-forever**, **Bingsu**, and **Meta** (SAM).

MIT License — full source, node documentation, and official download table at:  
https://github.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio
