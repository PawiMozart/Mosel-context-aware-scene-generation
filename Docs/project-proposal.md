# Mosel — Project Proposal
## Working title: Context-Aware Procedural Character Scene Generation

## Research area: 
Applied AI, image generation, computer vision and software engineering.

## Abstract

Mosel (Model and Muse) is an independent applied AI engineering and research project investigating the translation of natural-language descriptions into skeletal pose representations for character image generation.

The project focuses on two primary research questions: how reliably can natural-language descriptions be converted into OpenPose-compatible skeletal representations, and how effectively can these representations improve the accuracy of complex character poses in lightweight image-generation models?

The proposed approach uses a language model to interpret pose descriptions and a pose-construction component to generate the corresponding skeletal keypoints. Two potential construction methods will be investigated: modifying existing poses from a predefined library and generating keypoints directly from structured instructions. The resulting representations will be used to condition Stable Diffusion 1.5 through OpenPose and ControlNet.

A series of comparative experiments will evaluate conventional image generation, manually conditioned generation and automated pose conditioning. An additional general-purpose image-generation model and existing Text-to-Pose approaches will be considered as comparison points where technically feasible.

The project will assess pose accuracy through human evaluation and automated pose analysis, alongside anatomical realism and computational efficiency. Particular attention will be given to determining how closely automated pose construction approaches the results achievable using manually prepared skeletal representations.

Mosel aims to produce a documented and reproducible experimental system, investigate practical approaches to automated pose construction, and contribute useful tools and implementations to the open-source image-generation community, particularly users operating on consumer hardware.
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

Beyond the immediate research objectives, Mosel also serves as an opportunity to develop practical experience in applied AI engineering, model integration, experimentation and reproducible technical documentation.

### Broader Project Objectives

Mosel has two broader objectives beyond its immediate research questions.

**1. Professional Development**

The project aims to demonstrate my practical capabilities in AI engineering and applied research through the development of a functional, documented and reproducible system.

This includes experience in model integration, workflow automation, software development, experimental design, performance evaluation and technical documentation. The project will also provide a public record of development decisions, implementation challenges and experimental findings.


**2. Open-Source Contribution**

The project aims to release its tools, ComfyUI integrations, workflows and documentation for others to use and improve, with a focus on users running consumer hardware.
Where technically feasible, components developed during the project will be made publicly available for others to use, modify and improve. This may include pose-generation tools, model components, ComfyUI integrations and supporting documentation. I only ask for a mention to the original project

The broader intention is to explore practical ways of making specialised image-generation capabilities more accessible without requiring expensive or enterprise-level hardware.


## Central Research Idea

The central idea behind Mosel is to investigate whether natural-language descriptions can be reliably translated into structured skeletal representations that can guide character image generation.

Rather than relying on an image-generation model to interpret and reproduce complex character poses entirely through text prompts, Mosel proposes separating pose interpretation and construction from the image-generation process.

The proposed workflow consists of three primary stages:

**1. Natural-Language Interpretation**

A language model analyses a natural-language description and extracts relevant information about the intended character pose.

This includes identifying character actions, body orientation, limb positioning and relationships between individual body parts.

The extracted information is converted into structured pose instructions that can be used by subsequent components.

**2. Automated Pose Construction**

The structured instructions are translated into an OpenPose-compatible skeletal representation.

This stage will investigate two potential approaches:

- **Pose Library and Adjustment:** Select an existing skeletal pose from a predefined library and modify its keypoints to better match the requested description.
- **Direct Keypoint Generation:** Generate skeletal keypoint coordinates directly from structured pose instructions, without relying on a predefined pose template.

The effectiveness, complexity and practical limitations of these approaches will be investigated experimentally.

Existing Text-to-Pose research and implementations will also be examined. Where a suitable existing implementation can run within the available hardware constraints, it will be included as an additional experimental comparison.

**3. Conditioned Image Generation**

The resulting skeletal representation is passed to Stable Diffusion 1.5 through OpenPose and ControlNet.

The image-generation model uses the skeletal information alongside descriptive prompts to produce the intended character illustration.

This stage provides a means of evaluating whether automatically constructed skeletal representations can successfully guide image generation towards the originally requested pose.

### Research Approach

The project will investigate the proposed workflow through a series of comparative experiments.

Conventional Stable Diffusion 1.5 generation will establish a baseline for evaluating pose accuracy without specialised conditioning. Manually prepared OpenPose skeletons will establish what the image-generation model can achieve when supplied with an appropriately constructed pose representation.

These results will be compared against the automated Mosel workflow to determine how effectively natural-language interpretation and automated pose construction can reproduce the intended skeletal positions.

Where technically feasible, an existing Text-to-Pose implementation will also be tested to provide a comparison against an independently developed approach. Krea 2 Turbo will serve as an additional general-purpose generation baseline.

### Pose Evaluation and Validation

Each test scenario will begin with a natural-language description from which a predefined checklist of pose requirements will be created before generation.

For example, a description of a seated character might produce the following requirements:

- Left leg crossed over right leg.
- Right arm reaching forward.
- Torso leaning slightly forward.
- Head facing towards the intended direction.

The checklist will be used to evaluate both the constructed skeletal representation and the final generated image.

Automated skeletons will be rendered into visual representations and assessed against the checklist through human evaluation. The same requirements will then be used to assess the generated character illustration.

This approach allows the project to distinguish between errors introduced during natural-language interpretation and pose construction, and errors introduced during image generation.

### Measuring Success

The primary objective is to determine how much of the performance gap between conventional text-to-image generation and manually conditioned image generation can be closed through automated pose construction.

Conventional Stable Diffusion 1.5 will establish the baseline, while manually prepared OpenPose skeletons will provide a reference for what can be achieved with suitable structural guidance.

The automated Mosel workflow will be evaluated against the original natural-language description, rather than against its own generated skeleton.

Success will therefore be measured by the extent to which automated pose construction approaches the pose accuracy achieved using manually prepared skeletons, while reducing the need for manual intervention.

The project will also document cases where automated interpretation or skeletal construction fails, providing insight into the limitations of the proposed approach.

Through this investigation, Mosel aims to evaluate both the feasibility of automated natural-language-to-pose translation and its practical contribution to character image generation.
## Proposed Research Questions

The project will investigate the following research questions:

- How reliably can natural-language descriptions be translated into OpenPose-compatible skeletal representations?
- How effectively can those representations improve the accuracy of generated character poses?
  
## Proposed Architecture

Mosel is proposed as a modular natural-language-to-pose generation pipeline. Its primary purpose is to translate descriptive pose instructions into structured skeletal representations that can guide image generation.

The proposed architecture consists of the following stages:

**1. Natural-Language Input**

The process begins with a natural-language description of the intended character pose.

**2. Pose Interpretation**

A language model analyses the description and extracts relevant information, including character actions, body orientation, limb positioning and relationships between individual body parts.

The output is converted into structured pose instructions.

**3. Pose Construction**

The structured instructions are used to construct the desired character pose. Two approaches will be investigated:

- Procedural modification of existing poses from a predefined library.
- Direct generation of skeletal keypoints from structured instructions.

**4. OpenPose Representation**

The constructed pose is converted into an OpenPose-compatible skeletal representation containing the required body keypoints.

The resulting skeleton will be rendered for inspection and evaluated against the original pose requirements.

**5. Conditioned Image Generation**

The skeletal representation is passed to Stable Diffusion 1.5 through OpenPose ControlNet.

The original descriptive prompt is also supplied to the image-generation model to guide character appearance and scene content.

**6. Output and Evaluation**

The generated character illustration is evaluated against the original natural-language description and its predefined pose requirements.

Evaluation focuses on pose accuracy, anatomical realism and computational efficiency.

The architecture is modular, allowing individual components to be replaced, modified or evaluated independently as development progresses.

The availability, compatibility and effectiveness of individual components will be investigated during implementation and experimentation.

### Proposed Workflow

```mermaid
flowchart TD
    A["Natural-language input<br/>Single pose description"]
    B["Language model<br/>Pose interpretation"]
    C["Structured pose instructions<br/>Body positioning and actions"]
    D["Pose construction<br/>Library adjustment or direct keypoint generation"]
    E["OpenPose representation<br/>Skeletal keypoints"]
    F["SD1.5 + OpenPose ControlNet<br/>Conditioned image generation"]
    G["Generated character illustration"]
    H["Evaluation<br/>Pose accuracy and anatomical realism"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    C -->|Text prompt| F
    F --> G
    G --> H
```

The architecture represents the proposed initial implementation. Conversational integration and broader spatial conditioning are reserved for later development phases.
## Proposed Methodology

The project will follow an iterative development and experimental evaluation process. The objective is to develop a modular natural-language-to-pose generation pipeline and investigate whether automated skeletal construction can approach the pose accuracy achievable through manually prepared OpenPose representations.

The methodology will be divided into the following stages:

**1. Environment and Model Setup**

Establish a reproducible image-generation environment using Stable Diffusion 1.5, ComfyUI and a compatible OpenPose ControlNet model.

Configure Krea 2 Turbo as an additional general-purpose comparison model. Model versions, quantisation formats, dependencies and configurations will be documented.

**2. Baseline Establishment**

Generate a collection of character images using conventional text-to-image prompting without pose conditioning.

These results will establish the baseline for evaluating pose accuracy without explicit skeletal guidance.

**3. Manual Pose Conditioning**

Introduce OpenPose and ControlNet into the SD1.5 generation workflow.

Manually prepared skeletons will be used to guide image generation across the predefined test scenarios. This establishes the performance achievable when the intended skeletal representation is supplied directly.

**4. Automated Pose Construction**

Investigate methods for translating natural-language descriptions into structured pose instructions and OpenPose-compatible skeletal representations.

Two potential approaches will be explored:

- Selecting and modifying poses from a predefined library.
- Generating skeletal keypoints directly from structured instructions.

Where feasible, existing Text-to-Pose implementations will also be investigated and tested as an additional comparison.

**5. Pipeline Integration and Comparative Evaluation**

Integrate the language interpretation, pose construction and image-generation components into the automated Mosel workflow.

The initial experimental test set will target ten distinct natural-language pose descriptions, with ten generated images per description for each primary generation approach.

The four primary approaches will be:

- A — Krea 2 Turbo.
- B — Conventional SD1.5.
- C — SD1.5 with manually prepared OpenPose conditioning.
- D — SD1.5 with automated Mosel pose conditioning.

Each description will have a predefined checklist of pose requirements, established before generation. The same checklist will be used to evaluate the constructed skeletons and final generated images.

Results will be compared using human pose assessment, automated pose analysis, anatomical realism and computational efficiency.

The primary measure of success will be the proportion of the pose-accuracy gap between conventional SD1.5 and manually conditioned SD1.5 that is closed by the automated Mosel workflow.

**6. Application Integration and Demonstration**

Investigate integrating the completed Mosel pipeline with a character interaction frontend, such as SillyTavern.

This phase will explore extracting relevant character actions and scene information from conversational context, translating them into structured pose instructions and returning generated illustrations to the frontend.

**7. Spatial Relationship Exploration**

Investigate methods for improving the spatial relationships between characters and their surrounding environments.

Potential areas include character positioning relative to furniture, interactions with objects and additional conditioning techniques.

This phase will remain outside the initial research implementation and serve as a potential future extension.

Throughout development, implementation decisions, experimental configurations, unsuccessful approaches and technical limitations will be documented to support reproducibility.
## Experimental Variables

To ensure meaningful comparisons between generation approaches, experiments will distinguish between independent variables, dependent variables and controlled variables.

### Independent Variables

The primary independent variable is the image-generation approach being evaluated.

| Approach | Configuration |
|---|---|
| **A — General-purpose generation** | Quantized Krea 2 Turbo using its intended generation settings and descriptive prompting conventions. |
| **B — Conventional SD1.5** | Stable Diffusion 1.5 using conventional text-to-image prompting without pose conditioning. |
| **C — Manual OpenPose** | Stable Diffusion 1.5 using manually prepared OpenPose skeletons and ControlNet. |
| **D — Automated Mosel** | Stable Diffusion 1.5 using language-model interpretation, automated pose construction and OpenPose ControlNet. |
| **E — Existing Text-to-Pose** | An existing implementation, included where compatible with the available hardware and experimental setup. |

Approach E will be treated as an additional comparison rather than a prerequisite for the primary experiment.

### Dependent Variables

The dependent variables are the measurable outcomes used to evaluate each approach.

| Variable | Evaluation |
|---|---|
| **Pose accuracy** | Human checklist scoring and automated pose analysis against the original intended pose. |
| **Anatomical realism** | Human assessment of anatomical plausibility, proportional consistency and visible distortions. |
| **Computational efficiency** | Generation time, total pipeline execution time and peak memory consumption where measurable. |

### Controlled Variables

The following conditions will be kept consistent wherever technically feasible:

| Variable | Control |
|---|---|
| Test descriptions | The same ten natural-language descriptions will be used across the primary approaches. |
| Generation count | Ten images per description per approach, subject to practical feasibility. |
| Image resolution | The same output dimensions will be used wherever supported. |
| Evaluation criteria | All approaches will be assessed using the same pose requirements and evaluation criteria. |
| Character descriptions | Consistent textual descriptions will be supplied where applicable. No image references will be provided. |
| Hardware environment | Hardware configurations and resource allocation will be documented for each experiment. |

### Model-Specific Configurations

Sampling steps, guidance scales, prompting conventions and other model-specific parameters will not be artificially standardised across different generation systems.

Each model will be configured according to its recommended settings or experimentally established operating conditions. These configurations will be recorded to support reproducibility.

Within-model experiments will be used to isolate the contribution of individual components. In particular, conventional SD1.5 generation will be compared directly against SD1.5 with manual OpenPose conditioning while keeping the underlying generation settings consistent.

The primary B–C–D comparison will use pose accuracy as its central measurement. Krea 2 Turbo and any existing Text-to-Pose implementation will provide additional context rather than being included in the manual-versus-automated gap calculation.
## Evaluation Criteria

The effectiveness of Mosel will be evaluated through comparative experiments, with the primary objective of determining how effectively automated pose construction can approach the pose accuracy achievable through manually prepared skeletal representations.

Evaluation will focus on three primary criteria.

### 1. Pose Accuracy (Primary Criterion)

Pose accuracy is the central evaluation metric of the project. It measures how closely generated characters reproduce the intended body positions, movements and orientations described in the original natural-language input.

Pose accuracy will be assessed through two complementary methods.

**Human Evaluation**

Each test description will be converted into a predefined checklist of individual pose requirements before any images or skeletal representations are generated.

For example, a description of a seated character might produce the following requirements:

| Pose requirement | Score |
|---|---:|
| Left leg crossed over right leg | 0–2 |
| Right arm reaching forward | 0–2 |
| Torso leaning forward | 0–2 |
| Head facing the intended direction | 0–2 |
| Correct overall seated posture | 0–2 |
| **Total** | **/10** |

Each requirement will receive:
- **0:** Absent or incorrect.
- **1:** Partially achieved.
- **2:** Correctly achieved.

The same checklist will be used to evaluate the rendered skeletal representation and the final generated image.

Where practical, image evaluators will be blinded to the generation approach to reduce potential assessment bias. If evaluation is conducted by a single researcher, this limitation will be documented.

**Automated Pose Analysis**

Pose-estimation tools will be investigated to identify skeletal keypoints in generated images. Where detection is sufficiently reliable, these keypoints will be compared against the intended pose representation.

Analysis may include relative joint positioning, joint angles and limb orientation.

Automated measurements will be treated as supporting evidence rather than absolute ground truth. Failed or unreliable pose detections will be recorded separately rather than automatically classified as incorrect poses.

### 2. Anatomical Realism

This criterion evaluates whether generated characters exhibit physically plausible human anatomy, independently of whether they reproduce the intended pose.

Assessment will consider:
- Proportional consistency between limbs and torso.
- Plausible joint placement and articulation.
- Anatomical coherence of hands, arms and legs.
- Absence of significant anatomical distortions or generation artefacts.

The objective is not to enforce identical body proportions across generations, but to assess whether the resulting anatomy appears coherent and realistic.

### 3. Computational Efficiency

This criterion evaluates the computational resources and processing time required by each generation approach.

Measurements will include:
- Image-generation time.
- Total pipeline execution time.
- Peak memory consumption where measurable.
- Additional computational overhead introduced by language-model interpretation and pose construction.

The distinction between image-generation time and total pipeline execution time will be maintained to account for the additional processing required by Mosel.

### Comparative Assessment and Success Measurement

The primary comparison will use three Stable Diffusion 1.5 configurations:

- **B — Conventional SD1.5:** Establishes the baseline without pose conditioning.
- **C — Manual OpenPose:** Establishes the performance achievable using manually prepared skeletal guidance.
- **D — Automated Mosel:** Measures the performance of the automated natural-language-to-pose workflow.

The primary success measure will be the proportion of the performance gap between B and C that is closed by D.

The calculation will use the average pose adherence scores obtained from the same test scenarios. Results will also report the individual scores for B, C and D, ensuring that the gap-closure percentage is not presented without its underlying measurements.

Krea 2 Turbo and any feasible existing Text-to-Pose implementation will provide additional comparison points. They will be reported separately from the primary B–C–D gap-closure calculation.

Multiple generations will be produced for each test description to account for variation between outputs. Quantitative measurements will be supplemented by human assessment and documented observations.

The project will investigate whether automated pose construction can approach the pose accuracy achieved through manual skeletal guidance, while reducing the need for manual intervention.

### Quantifying Pose Accuracy and Gap Closure

The primary research objective is to determine how closely automated pose construction can approach the pose accuracy achievable through manually prepared skeletal representations.

This will be measured by comparing three Stable Diffusion 1.5 configurations:

- **B — Conventional SD1.5:** Establishes the baseline without pose conditioning.
- **C — Manual OpenPose:** Establishes the performance achievable using manually prepared skeletal guidance.
- **D — Automated Mosel:** Measures the performance of automated natural-language interpretation and pose construction.

The proportion of the performance gap closed by the automated workflow will be calculated using the following formula:

**Gap Closure (%) = [(D - B) / (C - B)] × 100**

Where:

- \(B\) represents the average pose accuracy score from conventional SD1.5.
- \(C\) represents the average pose accuracy score from manually conditioned SD1.5.
- \(D\) represents the average pose accuracy score from automated Mosel.

For example, if conventional SD1.5 achieves an average score of 4/10, manual OpenPose achieves 9/10, and automated Mosel achieves 7/10, the automated workflow has closed 60% of the performance gap.

A result of 100% indicates that automated Mosel has matched the average pose accuracy of manual conditioning. A result above 100% indicates that it has exceeded that reference.

This measurement will use pose accuracy scores evaluated against the original natural-language descriptions and their predefined pose requirements, rather than against the skeletons produced by the automated system.

The individual scores for B, C and D will also be reported alongside the gap-closure percentage. If the manual conditioning baseline does not outperform conventional generation, the gap-closure measurement will be considered undefined or uninformative for that experiment.

This provides a measurable indication of how effectively automated pose construction approaches the results achievable through manual intervention.

## Development Phases

Development will be divided into seven phases, progressing from individual model setup and baseline establishment to automated pose conditioning and practical application integration. The seventh stage is theoretical as of the moment and there are no plans to continue it.

### Phase 1: Stable Diffusion 1.5 Setup

Configure ComfyUI with Stable Diffusion 1.5 and establish a functional text-to-image generation workflow.

This phase will establish the initial environment, verify model compatibility and provide a baseline for conventional image generation.

### Phase 2: Krea 2 Turbo Integration

Configure Krea 2 Turbo within ComfyUI and establish a separate general-purpose image-generation workflow.

This phase will provide an additional comparison baseline, allowing Mosel's specialised approach to be evaluated against a more general-purpose generation model.

### Phase 3: Manual Pose Conditioning

Integrate OpenPose and ControlNet into the Stable Diffusion 1.5 workflow.

Manually prepared pose skeletons will be used to guide image generation across a range of character positions and levels of complexity.

The objective is to establish whether explicit skeletal conditioning improves pose accuracy compared with conventional text-to-image generation.

### Phase 4: Automated Pose Conditioning

Investigate methods for automatically translating natural-language descriptions into structured pose instructions and OpenPose-compatible skeletal representations.

This phase will explore procedural pose construction and potential language-model integration, with the objective of reducing the need for manually prepared pose skeletons.

The resulting pose representations will be passed to Stable Diffusion 1.5 through ControlNet to generate conditioned character illustrations.

### Phase 5: Comparative Evaluation

Conduct comparative experiments across the established generation approaches:

- Krea 2 Turbo.
- Conventional Stable Diffusion 1.5.
- Stable Diffusion 1.5 with manually prepared OpenPose conditioning.
- Stable Diffusion 1.5 with automated OpenPose conditioning.

Evaluate the approaches using the criteria established in this proposal: pose accuracy, anatomical realism, character consistency and computational efficiency.

Results will be documented and analysed to determine the effectiveness and limitations of each approach.

### Phase 6: Application Integration and Demonstration

Investigate integrating the completed Mosel pipeline with a character interaction frontend, such as SillyTavern.

The objective is to demonstrate how conversational context could be interpreted and translated into automatically generated character illustrations.

Potential implementation tasks include:

- Extracting relevant character actions and scene information from conversational context.
- Translating conversational descriptions into structured pose instructions.
- Generating OpenPose-compatible skeletons automatically.
- Passing the resulting pose information to the image-generation pipeline.
- Returning generated illustrations to the frontend as part of the interaction.

This phase will demonstrate the practical application of Mosel beyond isolated image-generation experiments. It will be treated as an extension of the core research rather than a prerequisite for its completion.

### Phase 7: Spatial Relationship Exploration

Investigate techniques for improving the spatial relationships between generated characters and their surrounding environments.

While OpenPose provides structural guidance over character positioning, it does not directly control how characters interact with furniture, objects or other environmental elements.

This phase will explore potential methods for extending Mosel beyond skeletal pose conditioning to improve environmental awareness and spatial consistency.

Potential areas of investigation include:

- Character positioning relative to furniture and environmental objects.
- Character interactions with objects, such as sitting on chairs or reaching for nearby items.
- Relative positioning between multiple characters.
- Consistency between character poses and their surrounding environment.
- Additional conditioning techniques that may improve spatial control.

The objective is to investigate whether additional structural representations and conditioning methods can complement OpenPose and provide greater control over character placement and environmental interactions.

This phase will be exploratory and will not form part of the initial project implementation or primary evaluation.

## Limitations and Scope

### Project Scope

The initial scope of Mosel will focus on improving character pose generation through specialised conditioning techniques, primarily using Stable Diffusion 1.5, OpenPose and ControlNet.

The project will investigate the following areas:

- Conventional text-to-image generation using Stable Diffusion 1.5.
- Comparative image generation using Krea 2 Turbo.
- Manual OpenPose skeleton construction and ControlNet conditioning.
- Automated conversion of natural-language instructions into structured pose representations.
- Integration of language models and image-generation components into a modular workflow.
- Comparative evaluation of pose accuracy, anatomical realism, character consistency and computational efficiency.

The initial implementation will concentrate on skeletal pose control rather than attempting to solve every aspect of spatial composition or scene generation.

### Technical Limitations

Several limitations may influence the development and evaluation of Mosel.

**Hardware Constraints**

Available computational resources will influence the models, configurations and generation resolutions that can be practically investigated. Model performance and execution requirements will therefore be documented within the context of the available hardware.

**Model Configuration**

Krea 2 Turbo will be evaluated using a quantized configuration rather than an unrestricted full-precision implementation. This may influence its performance and should be considered when interpreting comparative results.

**Prompting Experience**

I have greater familiarity with structured prompting approaches than with the descriptive natural-language prompting conventions commonly used with general-purpose image-generation models. Consequently, the Krea 2 Turbo baseline may not fully represent the model's capabilities when operated by an experienced practitioner.

**Automated Pose Construction**

The conversion of natural-language descriptions into accurate skeletal representations is an exploratory component of the project. The reliability and practical feasibility of this process have not yet been established.

**Evaluation Limitations**

Automated pose-estimation tools may struggle with stylised illustrations, unusual poses and partially obscured body parts. Human evaluation may also introduce subjective bias, particularly if conducted by a single researcher.

### Future Extensions

The initial project will prioritise pose accuracy through OpenPose and ControlNet. Broader spatial conditioning and environmental composition will remain outside the initial implementation.

Potential future extensions include:

- Improving the spatial relationships between characters and environmental objects.
- Exploring additional conditioning techniques for environmental and scene composition.
- Improving character consistency across multiple generated scenes.
- Integrating Mosel with conversational applications such as SillyTavern.

These extensions will be considered as the project develops and will depend on the findings and technical feasibility of the initial experiments.

## Related Work

Research into controllable image generation has produced several approaches for translating additional structural information into guidance for image-generation models. ControlNet and related conditioning techniques demonstrate how skeletal representations can provide explicit control over human positioning during image synthesis.

More recently, research has explored using language models to translate natural-language descriptions directly into skeletal keypoints.

### PointT2I

PointT2I, introduced by Lee, Lee and Kang, is a particularly relevant example of this approach.

The framework uses a language model to generate human pose keypoints from textual descriptions. These keypoints are subsequently converted into pose guidance for image generation. The framework also incorporates a feedback system intended to improve alignment between the original description, generated skeleton and final image.

This work is closely related to Mosel's central research question and establishes that language-model-based pose construction has already been investigated.

Mosel will examine PointT2I and related Text-to-Pose approaches to identify existing methods, implementation requirements and potential opportunities for further experimentation.

Where technically feasible, an existing implementation will be tested as an additional comparison. Particular consideration will be given to computational requirements, compatibility with consumer hardware and integration with the proposed SD1.5 and OpenPose workflow.

### Research Direction

Rather than assuming that natural-language-to-pose translation is an unexplored problem, Mosel will investigate how existing approaches can be adapted, evaluated and potentially extended within a lightweight, modular image-generation pipeline.

The project will place particular emphasis on practical implementation, pose-construction methods, reproducible evaluation and accessibility for users operating on consumer hardware.

The intended contribution will be established through the implementation and experimental findings rather than through an assumption of methodological novelty.
