# MeinaMix V11 — Batch Configuration

## Model
- **Checkpoint:** MeinaMix Meina V11
- **Architecture:** Stable Diffusion 1.5

## Generation Settings
| Parameter | Value |
|---|---|
| Steps | 20 |
| Seed | 1 (all images) |
| CFG | 8 |
| Sampler | Euler |
| Scheduler | Simple |
| Denoise | 1.00 |
| Resolution | 512 × 512 |
| Batch size | 1 |
| Negative Prompt | worst quality, low quality, blurry, low resolution, bad anatomy, bad hands, malformed fingers, extra fingers, missing fingers, extra limbs, deformed limbs, distorted face, poorly drawn eyes, text, watermark, signature |

## Experimental Conditions
- **Prompt set:** Standardised Prompt Set 01
- **Number of images:** 10
- **Pose conditioning:** None
- **Generation method:** Conventional text-to-image

## Notes
All ten prompts will use seed 1. The same seed will be applied to corresponding prompts across all comparison models, wherever supported.

This configuration serves as the unconditioned SD1.5 baseline for Mosel.

## Prompt Standardisation

- **Positive prompts:** Each image uses a different description from Standardised Prompt Set 01.
- **Negative prompt:** A single fixed negative prompt is used for all ten images.
- **Seed:** All images use seed 1.
- **Generation settings:** All other generation parameters remain fixed throughout the batch.

The same positive prompts, negative prompt and seed allocation will be used across comparison models wherever technically supported. Any model-specific deviations will be documented.
