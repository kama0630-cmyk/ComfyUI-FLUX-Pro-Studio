# FLUX Pro Studio — 1-Click LED Cockpit, 10-Group Context Bus & Flow-Matching Detail Daemon

> **v2.0.0 Release (Final FLUX.1 Edition)** — Works on **any FLUX.1-capable GPU** (**8GB–12GB+ VRAM**; FP8 / BF16 / GGUF Q4–Q8 supported). Includes both **`.safetensors` (`FLUX_Pro_Studio_v2.0.json`)** and **`GGUF` (`FLUX_Pro_Studio_GGUF_v2.0.json`)** editions on a clean **48-node / 10-group Shared Context Bus** layout with **4 In-Canvas Markdown Scrollbooks**, **11-loader `properties.models` 1-click auto-download**, and all optional Zone 4 detailers & Zone 5 1.5x Refiner **bypassed by default** for zero-error first runs.  
> **Verification Environment:** Tested and verified on **NVIDIA RTX 3080 Ti (12GB VRAM)**.

![FLUX Pro Studio V2.0](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/main/assets/banner_flux_pro_studio.png)

---

## Visual Quick-Start (Zero-Error Setup in 3 Clicks)

Drop [`FLUX_Pro_Studio_v2.0.json`](https://github.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/blob/main/workflows/FLUX_Pro_Studio_v2.0.json) (or [`FLUX_Pro_Studio_GGUF_v2.0.json`](https://github.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/blob/main/workflows/FLUX_Pro_Studio_GGUF_v2.0.json)) onto ComfyUI, click **Install Missing Custom Nodes**, pick **any FLUX.1 model**, and click **Queue Prompt**:

![Visual Quick-Start Cheat Sheet](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/main/assets/showcase_3_visual_quickstart.png)

> **Using Your Own FLUX.1 Checkpoint, GGUF, or LoRAs?** Reference defaults (`flux1-dev-fp8.safetensors`, `flux1-dev-Q5_K_M.gguf`, `Hyper-FLUX.1-dev-8steps-lora.safetensors`) are **NOT mandatory**. Close (`×`) the Missing Models popup anytime and pick any installed FLUX.1 model in `[1-1]` or swap LoRAs in `[1-7]`.

* **1-Click LED Cockpit UI (`web/flux_studio_cockpit.js`):** Interactive LED mode buttons, clickable aspect-ratio cards + `Swap W <-> H`, `T2I / I2I / Inpaint` switch, and 4 scroll-guarded in-canvas Markdown Scrollbooks.
* **8-Step Speed LoRA Preset vs. Standard 20-Step Base:** Ships tuned with `Hyper-FLUX.1-dev-8steps-lora` (`0.15`) for rapid **10-step (`FluxGuidance 2.0`)** drafts. For standard Base FLUX.1 without a speed LoRA, toggle Hyper-FLUX OFF in `[1-7]`, set `[2-9]` to `20 steps`, and raise `[2-2] FluxGuidance` to `3.0–3.5`.
* **Zero-Collision & Built-in VRAM Cleanup:** Independent `FluxStudio*` nodes, built-in `FluxStudioVRAMCleanup`, and automatic `SageAttention` safe fallback.

---

## Key Features

### 1. Golden 2-Switch Rule (`[2-8] WHICH` × `[2-7] WHEN`) — 4-Stage Preview & Polish
* **`[2-8] Selective Zone ON/OFF` (`WHICH`):** Toggle `[4-1..4-5]` (Face, Eyes, Hands, Feet, or optional custom YOLO detailer slot) and `[Zone 5]` (1.5x Full-Frame Refiner + Quality Finisher) ON in 1 click. All 6 optional groups start bypassed.
* **`[2-7] 4-Stage Master Switch` (`WHEN`):**
  1. **`1: [Fast Preview] Draft Roll`** — Runs Stage 1 only, caches the draft in RAM, and keeps `ComfyUI/output/` clean.
  2. **`2: [Instant Save]`** — `0.00s` skip! Saves your RAM-cached draft immediately (`FLUX_Pro_Studio_*.png`).
  3. **`3: [Polish & Save]`** — `0.00s` Stage 1 skip! Runs **only** the Zone 4/5 switches enabled in `[2-8]` and displays a Live A/B slider in `[3-3]`.
  4. **`4: [External Image]`** — Load any photo in `[2-6]`, equip desired Zone 4/5 tools, and polish cleanly.

> **💡 Forgot to Save Mode 1 Before Rolling the Next Seed? (`ComfyUI/temp/` Tip)**  
> `Mode 1` caches drafts in RAM and writes temporary PNGs only to `ComfyUI/temp/`. **Do NOT restart ComfyUI yet** — copy and rescue previous previews from `ComfyUI/temp/` before restarting ComfyUI!

![Stage 1 Draft vs Stage 3 Polish Proof](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/main/assets/showcase_1_preview_vs_polish.png)

### 2. Native FLUX.1 Controls & Flow-Matching Detail Daemon
* **`FluxGuidance` + `FluxStudioDetailDaemonPatcher`:** Shapes mid-step Flow-Matching sigmas (`0..1` space) on Stage 1 only to bring out skin pores, fabric weave, and depth with `0.00s` overhead and `0 MB` extra VRAM.
* **10-Group Shared Context Bus (`48 Nodes`):** Routes `MODEL`, `CLIP`, `VAE`, `POSITIVE`, and `NEGATIVE` cleanly across all detailers and the 1.5x refiner without wire clutter.

![FluxGuidance x Detail Daemon Real-Render Comparison](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio/main/assets/showcase_2_guidance_and_daemon.png)

---

## Installation & 1-Command Model Downloader

### Option 1 — ComfyUI-Manager / Comfy Registry (1-Click, Recommended)
* Search for **`FLUX Pro Studio`** in ComfyUI-Manager (or click **`Install Missing Custom Nodes`** after dropping either v2.0 JSON), or run `comfy node install flux-pro-studio`.

### Option 2 — GitHub + Community Packs
* https://github.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio + required `rgthree-comfy`; optional: `ComfyUI-Impact-Pack` + `Subpack` (Zone 4), `ComfyUI_UltimateSDUpscale` (Zone 5), `ComfyUI-KJNodes` (SageAttention), `ComfyUI-GGUF` (GGUF edition).
* **1-Command Downloader (on GitHub):** `python download_optional_models.py --group encoders` (or `speed_lora` / `detailers` / `upscaler` / `all`).

---

## Credits & License
Built upon open-source work by **Black Forest Labs**, **comfyanonymous**, **ByteDance**, **city96** (`ComfyUI-GGUF`), **rgthree**, **ltdrdata**, **kijai**, **ssitu**, **xinntao / ai-forever**, **Bingsu**, and **Meta**.  
MIT License — full source & direct model table at: https://github.com/kama0630-cmyk/ComfyUI-FLUX-Pro-Studio
