# Mosel — Project Proposal
## Working title: Context-Aware Procedural Character Scene Generation

## Research area: 
Applied AI, image generation, computer vision and software engineering.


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

Mosel is proposed as a modular image-generation pipeline consisting of several specialised components. Each component is responsible for a distinct stage of the generation process, allowing the system to interpret scene descriptions, construct structural guidance and generate images through a coordinated workflow.

The proposed architecture consists of the following stages:

**1. Natural-Language Input**

The process begins with a natural-language description supplied by the user. This may include conversational context, character descriptions, desired actions, poses, objects and environmental details.

**2. Scene Interpretation**

A language model analyses the input and extracts the relevant visual information. This includes identifying characters, their actions, intended body positions, objects and spatial relationships.

The output is converted into a structured representation of the intended scene, rather than relying exclusively on the original text description.

**3. Pose Construction**

The structured instructions are used to construct the desired character poses. This stage will investigate methods such as procedural pose construction, Text-to-Pose techniques and other pose-generation approaches.

The resulting poses can be represented using OpenPose-compatible skeletal keypoints, providing structural guidance for subsequent image generation.

**4. Spatial Conditioning**

Additional structural information may be generated to represent the environment and relationships between characters and objects. Potential techniques include depth maps, segmentation maps and reference images.

This stage is intended to address aspects of scene composition that skeletal pose information alone cannot adequately control.

**5. Conditioned Image Generation**

The resulting structural information is passed to Stable Diffusion 1.5 through ControlNet and other compatible conditioning methods.

The image-generation model combines these structural inputs with descriptive prompts to produce the final character illustration.

**6. Output and Evaluation**

The generated image is returned as the system output and evaluated against the original scene description. Evaluation will focus on pose accuracy, scene adherence, character consistency, visual quality and computational requirements.

The architecture is modular, allowing individual components to be replaced, modified or evaluated independently as the project develops.


```mermaid
flowchart TD
    A["Natural-language input<br/>Conversational context or scene description"]
    B["Language model<br/>Scene and pose interpretation"]
    C["Structured pose instructions<br/>Character, action and body positioning"]
    D["Pose construction<br/>Procedural methods or Text-to-Pose"]
    E["OpenPose representation<br/>Skeletal keypoints"]
    F["SD1.5 + OpenPose ControlNet<br/>Conditioned image generation"]
    G["Generated character illustration"]
    H["Evaluation<br/>Pose accuracy, scene adherence and consistency"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    C --> F
    F --> G
    G --> H
```


This is a proposed architecture. The availability, compatibility and effectiveness of individual components will be investigated during implementation and experimentation.

## Proposed Methodology

The project will follow an iterative development and experimental evaluation process. The objective is to develop a modular character pose-generation pipeline and investigate whether specialised pose conditioning can improve the ability of lightweight image-generation models to reproduce complex character positions.

The methodology will be divided into the following stages:

**1. Environment and Model Setup**

Establish a reproducible image-generation environment using Stable Diffusion 1.5 and a compatible OpenPose ControlNet model. Supporting tools and dependencies will be configured to enable pose-guided image generation.

**2. Baseline Establishment**

Generate a collection of character images using conventional text-to-image prompting without pose conditioning. These results will establish a baseline against which subsequent experiments can be compared.

**3. Pose Conditioning Experiments**

Introduce OpenPose and ControlNet into the generation workflow. Test a range of character positions, from relatively simple poses to more complex arrangements involving multiple limbs and body orientations.

Compare the resulting images against the baseline to evaluate whether explicit skeletal guidance improves pose accuracy.

**4. Natural-Language Interpretation**

Integrate a language model to interpret conversational descriptions and extract structured pose instructions. Investigate how reliably these instructions can be translated into suitable skeletal representations.

**5. Pose Construction and Automation**

Investigate methods for converting structured pose instructions into OpenPose-compatible skeletal keypoints. Initial experiments may use manually prepared poses or procedural construction before progressing towards more automated pose generation.

**6. Pipeline Integration**

Combine the language model, pose construction component and image-generation workflow into a modular pipeline. Evaluate the reliability of information transfer between components and identify limitations within the integrated system.

**7. Comparative Evaluation**

Conduct comparative experiments between conventional text-to-image generation, pose-conditioned generation and the fully integrated Mosel workflow.

Where technically feasible, experiments will use identical image resolutions and equivalent scene requirements. However, model-specific configurations, including sampling steps, guidance scales and prompting conventions, will be retained to reflect the intended operation of each generation system.

Rather than forcing identical settings across fundamentally different models, the evaluation will focus on the quality of their outputs relative to the same underlying tasks. Within-model experiments will additionally be conducted to isolate the contribution of individual components, particularly OpenPose conditioning.

Evaluation will consider pose accuracy, adherence to scene descriptions, visual quality, character consistency and computational requirements. Model configurations and experimental conditions will be documented to support reproducibility.

Experimental results, implementation decisions and limitations will be documented throughout development to support reproducibility and future investigation.

## Experimental Variables

To ensure meaningful comparisons between the different generation approaches, experiments will distinguish between independent variables, dependent variables and controlled variables.

The methodology will account for differences between general-purpose and specialised image-generation systems. Rather than forcing identical configurations across different models, each system will be evaluated using settings appropriate to its intended operation.

### Independent Variables

The primary independent variable is the image-generation approach being evaluated.

| Approach | Configuration |
|---|---|
| **A — General-purpose generation** |Krea-2-Turbo-Q4_K_M, using its recommended generation settings and prompting conventions. |
| **B — Conventional SD1.5** | Stable Diffusion 1.5 using conventional text-to-image prompting without pose conditioning. |
| **C — Pose-conditioned SD1.5** | Stable Diffusion 1.5 using manually supplied OpenPose skeletons and ControlNet. |
| **D — Mosel** | Integrated workflow using language-model interpretation, structured pose instructions, pose construction and OpenPose-conditioned image generation. |

### Dependent Variables

The dependent variables are the measurable outcomes used to evaluate each approach.

| Variable | Evaluation |
|---|---|
| **Pose accuracy** | How closely the generated character's body position matches the intended pose. |
| **Scene adherence** | How accurately the generated image follows the requested scene description. |
| **Visual quality** | Overall image quality, including anatomy, detail and visual coherence. |
| **Character consistency** | How reliably the character's visual appearance is maintained across different scenes. |
| **Generation efficiency** | Generation time and computational resources required to produce an image. |

### Controlled Variables

The following conditions will be kept consistent wherever technically feasible:

| Variable | Control |
|---|---|
| Scene requirements | The same underlying scene descriptions and intended poses will be used across approaches. |
| Image resolution | The same output dimensions will be used wherever supported. |
| Evaluation criteria | All approaches will be assessed using the same evaluation criteria. |
| Test scenarios | A predefined collection of scenes and character poses will be used. |
| Character descriptions | Consistent textual descriptions of character appearance will be supplied where applicable. No image references will be provided. |
| Hardware environment | Hardware configurations and resource allocation will be documented for each experiment. |

### Model-Specific Configurations

Sampling steps, guidance scales, prompting conventions and other model-specific parameters will not be artificially standardised across different generation systems.

Each model will be configured according to its recommended settings or experimentally established operating conditions. These configurations will be recorded to ensure that results can be reproduced.

Additional within-model experiments will be conducted where appropriate. For example, conventional SD1.5 generation will be compared directly against SD1.5 with OpenPose conditioning while keeping the underlying generation settings consistent.

This distinction allows the project to evaluate both the practical performance of different generation approaches and the individual contribution of specialised conditioning techniques.

## Evaluation Criteria

The effectiveness of Mosel will be evaluated through comparative experiments, with the primary objective of determining whether specialised pose conditioning improves the accuracy of complex character poses in lightweight image-generation models.

Evaluation will focus on four criteria, with pose accuracy receiving the greatest emphasis.

### 1. Pose Accuracy (Primary Criterion)

Pose accuracy is the central evaluation metric of the project. It measures how closely generated characters reproduce the intended body positions, movements and orientations described in the input.

Pose accuracy will be assessed through two complementary methods:

**Human Evaluation**

Generated images will be assessed against predefined pose requirements. Evaluators will judge whether specific aspects of the intended pose have been successfully reproduced.

A scoring rubric will be developed to assess individual pose requirements, such as limb placement, body orientation and overall posture.

Where practical, multiple evaluators will be used to reduce individual bias. If the project is evaluated by a single researcher, this limitation will be documented.

**Automated Pose Analysis**

Pose-estimation tools will be investigated to identify skeletal keypoints in generated images. Where detection is sufficiently reliable, these keypoints will be compared against the intended pose representation.

Analysis may include:

- Relative positioning of major body joints.
- Joint angles and limb orientation.
- Correspondence between intended and detected body positions.

Automated measurements will be treated as supporting evidence rather than absolute ground truth, particularly when dealing with stylised illustrations, unusual poses or partially obscured body parts.

### 2. Anatomical Realism

This criterion evaluates whether generated characters exhibit physically plausible human anatomy, independently of whether they reproduce the intended pose.

Assessment will consider:

- Proportional consistency between limbs and torso.
- Plausible joint placement and articulation.
- Anatomical coherence of hands, arms and legs.
- Absence of significant anatomical distortions or generation artefacts.

The objective is not to enforce identical body proportions across generations, but to assess whether the resulting anatomy appears coherent and realistic.

### 3. Character Consistency

Character consistency evaluates how reliably each approach maintains a character's described visual appearance across different poses and scenes.

Assessment will consider:

- Consistency of hair, clothing and other identifying features.
- Preservation of described character attributes.
- Unintended changes in appearance between generations.

Character consistency will be assessed using textual descriptions rather than image-reference conditioning. It is a secondary objective of the project rather than its primary research focus.

### 4. Computational Efficiency

This criterion evaluates the computational resources and processing time required by each generation approach.

Measurements will include:

- Image-generation time.
- Total pipeline execution time.
- Peak memory consumption where measurable.
- Additional computational overhead introduced by language-model interpretation and pose construction.

The distinction between image-generation time and total pipeline execution time will be maintained to account for the additional processing required by the integrated Mosel workflow.

### Comparative Assessment

Results will be compared across the different generation approaches using the same underlying scene requirements and evaluation criteria.

Multiple generations will be produced for each test scenario where practical, reducing the influence of individual generation outcomes.

Quantitative measurements will be supplemented by human assessment and documented observations. Results will be analysed to determine whether specialised pose conditioning improves pose accuracy, whether anatomical realism is maintained, and whether any improvements introduce trade-offs in character consistency or computational efficiency.

The primary measure of success will be an improvement in pose adherence, supported by automated analysis and human evaluation.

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
