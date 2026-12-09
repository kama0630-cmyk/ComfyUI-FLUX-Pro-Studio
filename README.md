# ComfyUI-FLUX-Pro-Studio

![FLUX Pro Studio V2.0](assets/banner_flux_pro_studio.png)

An integrated, model-agnostic ComfyUI studio rig, **1-Click LED Cockpit UI**, and native node pack for **FLUX.1** (**Final Edition `v2.0.0`**) — supporting both `.safetensors` FP8/BF16 models via [`workflows/FLUX_Pro_Studio_v2.0.json`](workflows/FLUX_Pro_Studio_v2.0.json) and quantized `.gguf` Q4–Q8 models via [`workflows/FLUX_Pro_Studio_GGUF_v2.0.json`](workflows/FLUX_Pro_Studio_GGUF_v2.0.json).

Built on a symmetrical **48-Node, 10-Group** studio layout with a **Shared Context Bus (`201..206`)**, **4 In-Canvas Markdown Scrollbooks**, **1-Click LED Cockpit UI (`web/flux_studio_cockpit.js`)**, **4-Stage Fast Preview & Selective Polish**, **Flow-Matching Detail Daemon**, **5-part selective `FaceDetailer` refinement**, and a **1.5x full-frame refiner + quality finisher** — with embedded **`properties.models` 1-click auto-download links** on all 11 loaders so both beginners and power users with custom checkpoints/LoRAs can run with zero errors.

> **Hardware Compatibility:** Runs on **any FLUX.1-capable GPU** (**8GB–12GB+ VRAM**; FP8 / BF16 / GGUF Q4–Q8 supported). All optional Zone 4 detailers (`[4-1..4-5]`) and Zone 5 (`1.5x Refiner`) start **bypassed by default** so Stage 1 stays fast and error-free on any card.  
> **Verification Environment:** Tested and verified on **NVIDIA RTX 3080 Ti (12GB VRAM)**.

## Visual Quick-Start (Zero-Error Setup in 3 Clicks)

![Visual Quick-Start Cheat Sheet](assets/showcase_3_visual_quickstart.png)

---

## 1. What's New in V2.0 (Final FLUX.1 Edition)

1. **1-Click LED Cockpit UI (`web/flux_studio_cockpit.js`) & 4 In-Canvas Scrollbooks**
   - Interactive LED mode buttons (`1. Fast Preview`, `2. Instant Save`, `3. Polish & Save`, `4. External Image`), clickable aspect-ratio cards + `Swap W <-> H`, `T2I / I2I / Inpaint` switch, and 4 scroll-guarded in-canvas Markdown guides.
2. **10-Group Shared Context Bus (`48 Nodes · 90 Links`)**
   - Clean 6-node `Context (rgthree)` bus routes `MODEL`, `CLIP`, `VAE`, `POSITIVE`, and `NEGATIVE` across Zones `4-1..4-5` and `Zone 5` without tangled wires.
3. **11-Loader 1-Click Auto-Download (`properties.models`) + Speed LoRA Ready**
   - Ships pre-configured with optional `Hyper-FLUX.1-dev-8steps-lora.safetensors` (`0.15`) for crisp **10-step (`FluxGuidance 2.0`)** fast drafts — or toggle it OFF in `[1-7]` for standard **20-step (`FluxGuidance 3.0–3.5`)** Base FLUX.1 generation.
4. **4-Stage Fast Preview & Selective Polish + Flow-Matching Detail Daemon**
   - **Mode 1 (`Fast Preview`)**: Drafts Stage 1 in RAM and `ComfyUI/temp/` while blocking Zone 4/5 and `output/` clutter.
   - **Mode 2 (`Instant Save`)**: Skips Stage 1 and detailers in `0.00s` to save immediately (`FLUX_Pro_Studio_*.png`).
   - **Mode 3 (`Polish & Save`)**: Skips Stage 1 in `0.00s` and runs only the Zone 4/5 switches toggled ON in `[2-8]`.
   - **Mode 4 (`External Image`)**: Polishes any external image loaded in `[2-6]`.
   - `FluxStudioDetailDaemonPatcher` (`0.15`, ON by default) shapes mid-step Flow-Matching sigmas (`0..1` space) on Stage 1 only with `0.00s` overhead.

![Stage 1 Draft vs Stage 3 Polish Proof](assets/showcase_1_preview_vs_polish.png)

![FluxGuidance x Detail Daemon Real-Render Comparison](assets/showcase_2_guidance_and_daemon.png)

---

## 2. Installation (1-Click Missing Nodes & Missing Models)

### Option 1 — ComfyUI-Manager / Comfy Registry (1-Click, Recommended)
1. **Nodes (1-Click)**: Search for **`FLUX Pro Studio`** in ComfyUI-Manager, or drop [`workflows/FLUX_Pro_Studio_v2.0.json`](workflows/FLUX_Pro_Studio_v2.0.json) (or [`workflows/FLUX_Pro_Studio_GGUF_v2.0.json`](workflows/FLUX_Pro_Studio_GGUF_v2.0.json)) onto ComfyUI and click **`Install Missing Custom Nodes`**.
2. **Or via Comfy CLI**: `comfy node install flux-pro-studio`

### Option 2 — Manual `git clone`
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio.git
cd ComfyUI-FLUX-Pro-Studio
pip install -r requirements.txt
```

### Required & Optional Community Node Packs
| Custom Node Pack | Repository | Required? | Purpose in Workflow |
| :--- | :--- | :---: | :--- |
| **rgthree-comfy** | https://github.com/rgthree/rgthree-comfy | **Yes** | `Power Lora Loader`, `Fast Groups Bypasser`, `Context`, `Image Comparer` |
| **ComfyUI-Impact-Pack** + **Impact-Subpack** | https://github.com/ltdrdata/ComfyUI-Impact-Pack & https://github.com/ltdrdata/ComfyUI-Impact-Subpack | Optional *(Zone 4)* | `FaceDetailer`, `SAMLoader`, `UltralyticsDetectorProvider` |
| **ComfyUI_UltimateSDUpscale** | https://github.com/ssitu/ComfyUI_UltimateSDUpscale | Optional *(Zone 5)* | `UltimateSDUpscale` 1.5x full-frame refiner |
| **ComfyUI-KJNodes** | https://github.com/kijai/ComfyUI-KJNodes | Optional | `PathchSageAttentionKJ` (`auto` safe fallback built in) |
| **ComfyUI-GGUF** | https://github.com/city96/ComfyUI-GGUF | Optional *(GGUF edition)* | `UnetLoaderGGUF` for `FLUX_Pro_Studio_GGUF_v2.0.json` |

---

## 3. Models, 1-Click Auto-Download & Using Your Own Models / LoRAs

**1-Click Auto-Download + In-Canvas Links:** Both workflow JSONs embed verified `properties.models` metadata across **11 loaders** so dropping the JSON onto ComfyUI triggers the built-in **Missing Models** 1-click downloader automatically, and the **Zone 1 Scrollbook** provides direct clickable links.

> **Already Using Your Own FLUX.1 Checkpoint, GGUF, or LoRAs?**  
> Reference defaults (`flux1-dev-fp8.safetensors`, `flux1-dev-Q5_K_M.gguf`, `Hyper-FLUX.1-dev-8steps-lora.safetensors`) and optional extras are **NOT mandatory**. Simply close (`×`) the Missing Models popup and swap freely:
> * **Custom `.safetensors` / `.gguf`:** Pick any installed FLUX.1 model in **`[1-1]`**.
> * **Custom LoRAs or Standard 20-Step Base:** Add/toggle LoRAs in **`[1-7]` Power Lora Loader** (toggle Hyper-FLUX OFF and set `[2-9]` to `20 steps` + `[2-2] FluxGuidance` to `3.0–3.5` for pure Base models).
> * **Bypassed Modules Stay Error-Free:** Zones `[4-1..4-5]` and `[Zone 5]` ship bypassed so missing optional detectors/upscalers never block generation.

### Direct Download Table & 1-Command Script
| Group / Zone | Model File | Target Folder (`ComfyUI/models/...`) | Official Source |
| :---: | :--- | :--- | :--- |
| **encoders (`[1-4]`)** | `clip_l.safetensors` | `clip/` | [comfyanonymous/flux_text_encoders](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/clip_l.safetensors) |
| **encoders (`[1-4]`)** | `t5xxl_fp8_e4m3fn.safetensors` | `clip/` | [comfyanonymous/flux_text_encoders](https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp8_e4m3fn.safetensors) |
| **encoders (`[1-5]`)** | `ae.safetensors` | `vae/` | [Comfy-Org / Black Forest Labs VAE](https://huggingface.co/Comfy-Org/Lumina_Image_2.0_Repackaged/resolve/main/split_files/vae/ae.safetensors) |
| **Default `.safetensors`** | `flux1-dev-fp8.safetensors` *(or any FLUX.1)* | `diffusion_models/` | [Kijai/flux-fp8](https://huggingface.co/Kijai/flux-fp8/resolve/main/flux1-dev-fp8.safetensors) |
| **Default `GGUF`** | `flux1-dev-Q5_K_M.gguf` *(GGUF edition)* | `unet/` | [unsloth/FLUX.1-dev-GGUF](https://huggingface.co/unsloth/FLUX.1-dev-GGUF/resolve/main/flux1-dev-Q5_K_M.gguf) |
| **speed_lora (`[1-7]`)** | `Hyper-FLUX.1-dev-8steps-lora.safetensors` | `loras/flux/` | [ByteDance/Hyper-SD](https://huggingface.co/ByteDance/Hyper-SD/resolve/main/Hyper-FLUX.1-dev-8steps-lora.safetensors) |
| **detailers (`[1-6]`, `4-1..4-4`)** | `sam_vit_b_01ec64.pth`, `face_yolov8m.pt`, `Eyeful_v2-Paired.pt`, `hand_yolov8s.pt`, `foot-yolov8x-v20.pt` | `sams/`, `ultralytics/bbox/` | [SAM ViT-B](https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth) · [Face](https://huggingface.co/Bingsu/adetailer/resolve/main/face_yolov8m.pt) · [Eyes](https://huggingface.co/ashllay/YOLO_Models/resolve/main/bbox/Eyeful_v2-Paired.pt) · [Hands](https://huggingface.co/Bingsu/adetailer/resolve/main/hand_yolov8s.pt) · [Feet](https://huggingface.co/vladmandic/yolo-detailers/resolve/main/foot-yolov8x-v20.pt) |
| **Optional `4-5`** | Custom YOLO detector slot *(bypassed by default)* | `ultralytics/bbox/` | Swap freely in `[4-5a]` |
| **upscaler (`Zone 5`)** | `RealESRGAN_x2.pth` | `upscale_models/` | [ai-forever/Real-ESRGAN](https://huggingface.co/ai-forever/Real-ESRGAN/resolve/main/RealESRGAN_x2.pth) |

```bash
# Optional 1-command CLI downloader (excluded from Registry ZIP via .comfyignore)
python download_optional_models.py --list
python download_optional_models.py --group encoders    # clip_l + t5xxl_fp8 + ae.safetensors
python download_optional_models.py --group speed_lora  # ByteDance Hyper-FLUX 8-step speed LoRA
python download_optional_models.py --group detailers   # SAM ViT-B + Face, Eyeful Eyes, Hands, Feet YOLO
python download_optional_models.py --group upscaler    # RealESRGAN_x2 (Zone 5)
python download_optional_models.py --group all         # All 10 models above
```

---

## 4. User Manual & Golden 2-Switch Rule (`[2-8] WHICH` × `[2-7] WHEN`)

* **`[2-8] Selective Zone ON/OFF`** chooses **WHICH** zones are active (`[4-1..4-5]`, `[Zone 5]`).
* **`[2-7] 4-Stage Master Switch`** chooses **WHEN** to run Stage 1 vs. Saving vs. Polishing (`1: Fast Preview` → `2: Instant Save` → `3: Polish & Save` → `4: External Image`).

> **💡 Preview Storage & Accidental Skip Rescue (`ComfyUI/temp/` Tip)**  
> `Mode 1 (Fast Preview)` keeps `ComfyUI/output/` clean by caching drafts in RAM and writing temporary PNGs only to **`ComfyUI/temp/`**. Forgot to save before rolling the next seed? **Do NOT restart ComfyUI yet** — copy and rescue any previous draft from **`ComfyUI/temp/`** before closing ComfyUI *(auto-cleaned on restart)*. Mode 2/3/4 final renders save cleanly as `FLUX_Pro_Studio_*.png`.

---

## 5. Included Custom Nodes (`FluxStudio*` + `WEB_DIRECTORY`)

All 7 custom nodes use independent `FluxStudio*` class IDs so this pack installs cleanly alongside `ComfyUI-Z-Image-Pro-Studio`, `ComfyUI-Krea2-Studio-Pack`, `ComfyUI-SDXL-Pro-Studio`, and `ComfyUI-Wan22-5B-Video-Studio`:

* `FluxStudioModeSwitch` — Lazy T2I / I2I / Inpaint router
* `FluxStudioResolutionSelector` — 13 presets + custom size (native 16-channel FLUX latent)
* `FluxStudioPreviewPolishSwitch` — 4-stage Fast Preview / Instant Save / Polish / External Image router
* `FluxStudioFinalSaveGate` — Lazy output gate for `SaveImage` and A/B Comparer
* `FluxStudioDetailDaemonPatcher` — FLUX.1 Flow-Matching (`0..1`) Detail Daemon curve patcher
* `FluxStudioQualityMaster` — Soft blend (`0.25`), fabric sharpen, and optical sensor grain (`0.012`) finisher
* `FluxStudioVRAMCleanup` — Built-in pass-through VRAM cleanup between passes

---

## 6. Credits & License
Built upon open-source work from **Black Forest Labs**, **comfyanonymous**, **ByteDance** (`Hyper-FLUX`), **city96** (`ComfyUI-GGUF`), **rgthree**, **ltdrdata** (`Impact-Pack`), **kijai** (`KJNodes`), **ssitu** (`UltimateSDUpscale`), **xinntao / ai-forever** (`Real-ESRGAN`), **Bingsu**, and **Meta** (`SAM`).  
MIT License — see [LICENSE](LICENSE).

---

## Support & Community — Kama Pro Studio
> ☕ **Support Kama Pro Studio:** If these free open-source workflows save you time, you can buy me a coffee at [**ko-fi.com/kamaprostudio**](https://ko-fi.com/kamaprostudio) or follow release updates and 2K previews on X [**@kamaprostudio**](https://x.com/kamaprostudio) — thank you for your support!
