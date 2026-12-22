# Mosel — Project Proposal
## Working title: Context-Aware Procedural Character Scene Generation

## Research area: 
Applied AI, image generation, computer vision and software engineering.
### The central research idea
Investigate whether relatively lightweight image-generation models, particularly Stable Diffusion 1.5, can achieve more reliable and controllable character generation through specialised tools and modular workflows.


## Abstract

Mosel (Model and Muse) is an independent applied AI research and engineering project exploring the capabilities of lightweight image-generation models, with a particular focus on Stable Diffusion 1.5 (SD1.5).

The project investigates whether specialised tools and modular workflows can improve the accuracy, consistency, controllability and computational efficiency of character image generation, particularly when dealing with complex poses and interactions with surrounding objects.

The proposed approach combines language models for natural-language scene interpretation, pose-generation techniques such as OpenPose, spatial conditioning, and image synthesis through SD1.5 and ControlNet. By separating these processes into specialised stages, the project aims to reduce reliance on conventional text-to-image prompting and provide greater control over the resulting compositions.

A series of comparative experiments will evaluate conventional image generation against increasingly structured workflows, examining pose accuracy, scene adherence, character consistency, visual quality and computational requirements.

## Background

Modern image-generation systems have made significant advances in producing detailed and visually compelling images from natural-language descriptions. Diffusion-based models, particularly Stable Diffusion and its successors, have made image synthesis increasingly accessible through open models, community-developed checkpoints and specialised extensions.

However, generating an image that looks convincing is not necessarily the same as generating one that accurately follows a complex description. Precise body positioning, interactions between characters and objects, spatial relationships, and consistency across multiple scenes remain challenging aspects of text-to-image generation.

Several techniques have emerged to address these limitations. ControlNet allows additional structural information, such as pose keypoints, depth maps and edge maps, to guide image generation. OpenPose provides a representation of human body positioning that can be used to condition the generation process. Other approaches, including reference images and segmentation maps, offer additional ways to influence composition and visual consistency.

These techniques provide greater control over image generation, but often require separate tools, manual preparation or carefully constructed workflows. This creates an opportunity to investigate whether these components can be combined into a more automated and structured system.

Rather than attempting to compete with larger general-purpose image-generation models in raw visual quality, Mosel seeks to determine how far smaller models can be pushed through intelligent engineering, specialised conditioning and system optimisation.

The intended outcome is a documented, reproducible image-generation pipeline alongside an evaluation of its capabilities, limitations and practical trade-offs.
The proposed architecture is:


## Problem Statement

Lower-capability and lightweight image-generation models often struggle to accurately reproduce complex character poses from natural-language descriptions. While these models can generate visually appealing images, their ability to follow precise instructions involving body positioning, limb placement, posture and interaction with surrounding objects can be inconsistent.

This limitation becomes particularly apparent in scenes requiring less conventional poses, such as a character sitting with crossed legs, leaning against furniture, reaching for an object or interacting physically with another character. Even when these instructions are clearly described in a prompt, the generated result may deviate significantly from the intended pose.

Larger and more advanced image-generation models may offer improvements in these areas, but they can also require greater computational resources. This creates an opportunity to investigate whether lightweight models can achieve better pose accuracy without relying on substantially larger models.

Mosel aims to address this challenge by exploring the use of specialised conditioning techniques, including OpenPose and ControlNet, alongside structured scene interpretation and modular workflows. The central research problem is whether these techniques can meaningfully improve the ability of lightweight image-generation models to reproduce complex character poses and interactions.

## Research Motivation

This project is motivated by an interest in exploring the engineering possibilities of existing image-generation models rather than relying exclusively on increasingly large and computationally demanding systems.

The rapid development of generative AI has demonstrated the capabilities of large models, but it also raises an interesting engineering question: how much can be achieved by combining smaller models with specialised tools, structured inputs and carefully designed workflows?

Mosel provides an opportunity to investigate this question through practical experimentation. By using Stable Diffusion 1.5 as a starting point, the project will explore whether improvements in scene interpretation, pose conditioning and workflow orchestration can compensate for some of the limitations of conventional image generation.

Beyond the immediate goal of improving character scene generation, the project aims to develop practical experience in applied AI engineering, model integration, experimentation and reproducible technical documentation. Both successful approaches and unsuccessful experiments will be documented to establish what works, what does not, and where the limitations remain.

## Central Research Idea

The central idea behind Mosel is to improve the complex pose-generation capabilities of lightweight image-generation models through a modular, context-aware workflow.

Rather than relying on a single image-generation model to interpret a natural-language description and reproduce every aspect of the requested scene, Mosel proposes dividing the process into specialised stages. Each stage is responsible for a specific task, allowing different models and techniques to contribute where they are most effective.

The proposed workflow begins with a language model interpreting the user's description and extracting relevant visual information, including character actions, body positions, objects and spatial relationships. This information is then translated into structured instructions that can guide pose construction and other forms of spatial conditioning.

These instructions are subsequently passed to an image-generation model, such as Stable Diffusion 1.5, using specialised conditioning techniques including OpenPose and ControlNet. The objective is to provide the image-generation model with more explicit structural guidance than conventional text-to-image prompting alone.

By separating interpretation, pose construction and image synthesis, Mosel aims to reduce the burden placed on the image-generation model itself. This approach will be investigated to determine whether specialised components and improved workflow orchestration can compensate for some of the limitations of smaller image-generation models.

The project will evaluate this approach experimentally, with particular emphasis on complex character poses, scene adherence, visual consistency and computational requirements.

### Proposed research questions
## Proposed Research Questions

The project will investigate the following research questions:

1. **Pose Accuracy:** To what extent can OpenPose and ControlNet improve the accuracy of complex character poses in lightweight image-generation models?

2. **Natural-Language Interpretation:** Can a language model reliably translate conversational descriptions into structured visual instructions suitable for image generation?

3. **Spatial Relationships:** Can specialised conditioning techniques improve the representation of spatial relationships and interactions between characters, furniture and other objects?

4. **Character Consistency:** Can modular generation workflows maintain a character's visual appearance across different poses, scenes and compositions?

5. **Computational Efficiency:** Can a lightweight image-generation model, supported by specialised components, achieve better practical results relative to its computational requirements than conventional generation approaches?
### Proposed methodology
We'll compare three approaches:
| Approach | Description |
|---|---|
| **A — General generation** | Krea 2 Turbo or another suitable general-purpose baseline. |
| **B — Conventional SD1.5** | SD1.5 with manually written prompts and pose references. |
| **C — Mosel** | Automated scene interpretation, pose construction and specialised conditioning. |

All approaches will be tested against the same collection of scene descriptions wherever technically feasible.
