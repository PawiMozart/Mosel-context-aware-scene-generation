# Mosel — Architecture Overview

## 1. Purpose

This document outlines the proposed software architecture of Mosel (Model and Muse).

Mosel is an independent applied AI engineering project investigating the automated construction of skeletal poses from natural-language descriptions.

The architecture is designed to support the interpretation, retrieval, modification and construction of skeletal poses through a modular system, with an initial focus on two-dimensional pose representations compatible with OpenPose and Stable Diffusion ControlNet.

Mosel is intended to operate through ComfyUI, providing users with an accessible interface for loading language models, constructing poses and connecting the resulting outputs to existing image-generation workflows.

The system is designed to remain computationally accessible on consumer-grade hardware while allowing independent development, community contributions and future expansion beyond its initial implementation.

## 2. Architectural Objectives

The architecture is guided by the following objectives:

- **Modularity:** Separate language interpretation, pose retrieval, construction, validation and output generation into distinct components.
- **Model independence:** Allow different compatible language models to operate with Mosel Core without requiring changes to the underlying pose-processing architecture.
- **Format independence:** Maintain an internal anatomical representation independent of external pose formats such as OpenPose.
- **Hierarchical representation:** Separate simplified complete-body templates from more detailed, independently reusable anatomical components.
- **Extensibility:** Allow additional anatomical landmarks, skeletal information and output formats to be introduced without requiring a complete redesign.
- **Computational efficiency:** Prioritise library retrieval and geometric operations over computationally expensive generative processes where practical.
- **Reusability:** Allow complete-body templates and detailed anatomical components to be stored and reused across different pose-construction tasks.
- **Community development:** Allow contributors to develop alternative language models, compatible forks, pose libraries and output adapters.
- **Integration:** Provide a ComfyUI extension that connects Mosel's functionality to existing image-generation workflows.

## 3. High-Level System Architecture

Mosel will consist of several independent but interconnected components.

The primary architecture separates the language model, Mosel Core, pose library, output adapters and ComfyUI integration.

### 3.1 Language Model

The language model interprets natural-language descriptions and translates them into structured pose requirements.

It is not responsible for directly constructing the complete skeletal representation.

Instead, it identifies relevant actions, body positions, orientations, relationships and anatomical requirements that can be processed by Mosel Core.

The language model will be independently replaceable, allowing users to load different compatible models.

The initial distribution format under consideration is GGUF, allowing quantised language models to be loaded using an appropriate inference runtime.

This approach allows:

- Official Mosel language models.
- Fine-tuned versions of official models.
- Community-trained models.
- Specialised models optimised for particular interpretation tasks.
- Compatible models developed by independent contributors.

The language model and Mosel Core will communicate through a defined interface so that alternative models can be used without requiring changes to the underlying pose-processing system.

### 3.2 Mosel Core

Mosel Core contains the primary functionality responsible for interpreting structured requirements and processing skeletal configurations.

Its responsibilities include:

- Processing structured pose requirements.
- Retrieving suitable complete-body templates.
- Retrieving compatible anatomical components.
- Integrating retrieved components.
- Modifying skeletal configurations.
- Constructing new configurations where required.
- Validating the resulting pose.
- Preparing the internal representation for output conversion.

Mosel Core will remain independent of the particular language model used to interpret a request.

This separation allows the core architecture to remain stable while language models and their implementations evolve independently.

### 3.3 Pose Library

The pose library stores reusable skeletal configurations and anatomical components.

It provides the data required by Mosel Core to retrieve and construct poses.

The library will contain:

- Complete-body pose templates.
- Detailed anatomical components.
- Definitions of skeletal landmarks and their relationships.
- Attachment definitions describing how components connect to the primary skeletal structure.
- Metadata describing pose categories, orientations and characteristics.

The library will remain independent of the software responsible for retrieving and modifying its contents.

This allows pose data to be expanded, edited, distributed and reused without requiring changes to the underlying software.

### 3.4 Output Adapters

Output adapters translate Mosel's internal anatomical representation into formats supported by external applications.

Each adapter will have one specific output responsibility and operate independently of other adapters.

The initial implementation will prioritise OpenPose-compatible skeletal guidance for Stable Diffusion 1.5 and OpenPose ControlNet.

Adapters will be:

- Independently developed.
- Independently distributed.
- Manually installed by users.
- Independently maintained and updated.
- Removable without affecting Mosel Core.

Mosel Core will not be restricted by the anatomical or formatting limitations of individual adapters.

Each adapter will implement the required interface for receiving and converting Mosel's internal representation.

Community developers will be able to create additional adapters without modifying Mosel Core.

### 3.5 ComfyUI Integration

ComfyUI will provide the primary user interface and workflow integration for Mosel.

A dedicated ComfyUI extension will expose Mosel's functionality through custom nodes.

The extension will provide functionality for:

- Loading compatible Mosel language models.
- Configuring model inference.
- Providing natural-language pose descriptions.
- Interacting with Mosel Core.
- Selecting installed output adapters.
- Passing generated outputs to other ComfyUI nodes.

The model-loading functionality will use an appropriate inference runtime capable of loading the selected model format.

For GGUF models, this may involve an integration with llama.cpp or another compatible inference implementation.

ComfyUI will act as the host environment rather than containing the fundamental pose-construction logic itself.

This separation will allow Mosel Core and its components to remain independently maintainable and potentially usable outside ComfyUI in the future.

## 4. Internal Anatomical Representation

A fundamental architectural principle is the separation of Mosel's internal anatomical representation from the formats required by external applications.

Mosel will use a hierarchical anatomical representation consisting of two primary levels.

### 4.1 Complete-Body Templates

Complete-body templates provide the simplified skeletal structure used to establish the overall body configuration.

They contain the primary anatomical landmarks required to represent whole-body positioning, including:

- Head.
- Neck.
- Sternum.
- Spine.
- Tailbone.
- Left and right shoulders.
- Left and right elbows.
- Left and right wrists.
- Left and right hips.
- Left and right knees.
- Left and right feet.

These templates provide the foundation for representing common body configurations, such as standing, sitting, kneeling, crouching and lying down.

The initial pose retrieval system will prioritise complete-body templates as the starting point for pose construction.

### 4.2 Detailed Anatomical Components

Detailed anatomical components provide additional information beyond the simplified complete-body template.

These components will be stored independently and designed to connect to corresponding landmarks within the primary skeletal structure.

Potential components include:

- Face: Detailed facial landmarks and features.
- Hands: Palm structure and hand positioning.
- Fingers: Individual finger landmarks and joint positions.
- Feet: Detailed foot structure and positioning.
- Toes: Individual toe landmarks and joint positions.

For example, a detailed hand component would connect to the wrist landmark of the complete-body template. Its position and orientation would be determined relative to that attachment point.

Similarly, detailed facial information would connect to the head, while detailed foot configurations would connect to the corresponding primary foot landmarks.

This hierarchical approach allows detailed anatomical components to be reused across different complete-body templates without requiring every possible combination to be stored as a separate complete pose.

### 4.3 Hierarchical Structure and Extensibility

The relationship between complete-body templates and detailed anatomical components will be maintained through defined attachment points and compatible coordinate conventions.

This will allow Mosel to:

- Retrieve complete-body templates independently.
- Retrieve detailed anatomical components independently.
- Attach compatible components to existing skeletal structures.
- Modify individual components without reconstructing the entire body.
- Expand the anatomical representation without changing the fundamental architecture.

The exact anatomical hierarchy, landmark definitions and attachment conventions will be specified in the Anatomical Representation document.

## 5. Pose Library

The pose library will serve as a structured repository of reusable skeletal configurations and anatomical components.

Complete-body templates will be prioritised during the initial implementation.

Detailed anatomical components will provide additional functionality as the retrieval and construction systems develop.

The library will remain independent of the software components responsible for retrieving and modifying its contents.

This separation will allow anatomical data to be expanded, edited and reused without requiring changes to the underlying software.

Community-created pose libraries and independently distributed packs will also be supported through the library's defined data specifications.

## 6. Language Interpretation and Pose Retrieval

Mosel will use a lightweight language model to interpret natural-language descriptions and translate them into structured pose requirements.

Rather than directly generating skeletal coordinates, the language model will identify relevant actions, body positions, orientations and anatomical requirements.

These interpretations will be converted into structured identifiers and attributes that can be used by the pose retrieval system.

For example, a description of a person sitting while reaching towards an object may be interpreted as:

- A seated complete-body template.
- A forward-leaning torso configuration.
- An extended reaching arm component.
- A relevant hand configuration, where required.

The retrieval system will use these structured requirements to search the pose library for suitable configurations.

The language interpretation model and pose retrieval system will remain separate components.

This will allow the interpretation model to be modified, replaced or fine-tuned without requiring changes to the library itself.

The initial development priority is to establish reliable language interpretation and complete-body template retrieval before introducing more complex pose modification.

## 7. Pose Construction Methodology

The initial system will investigate a library-based approach to pose construction.

Rather than requiring a generative model to produce every skeletal configuration from scratch, Mosel will prioritise retrieving existing configurations and adapting them to satisfy the interpreted natural-language description.

The intended development progression is:

1. **Complete-body template retrieval:** Retrieve an appropriate complete-body configuration from the library.
2. **Anatomical component retrieval:** Identify and retrieve compatible detailed body-part configurations where required.
3. **Component integration:** Attach retrieved anatomical components to their corresponding landmarks within the primary skeletal structure.
4. **Procedural adjustment:** Modify joint positions, orientations and relationships to better satisfy the requested pose.
5. **Procedural construction:** Where suitable library configurations are unavailable, construct new skeletal configurations using predefined anatomical structures and geometric constraints.

Library retrieval will remain the preferred approach where suitable configurations are available, reducing the need for more computationally expensive construction processes.

The exact retrieval, integration and adjustment methods will be defined in the Pose Construction specification.

## 8. Validation

Constructed skeletal configurations will undergo validation before being exported to external applications.

Validation will investigate:

- Structural consistency.
- Anatomical connectivity.
- Compatibility between attached components.
- Joint positioning and alignment.
- Anatomical plausibility.
- Completeness of required skeletal information.

The validation system will operate on Mosel's internal representation rather than relying exclusively on the requirements of its output format.

Output adapters will also be responsible for checking whether the resulting conversion is compatible with their respective target formats.

Detailed validation methods and testing procedures will be defined in the Validation and Testing specification.

## 9. Output and Integration

The initial output target is OpenPose-compatible skeletal guidance for integration with Stable Diffusion 1.5 and OpenPose ControlNet.

Output generation will be handled through independent adapters rather than being embedded within the core pose-construction system.

Each adapter will provide a specific output capability and will be installed separately by users.

The ComfyUI extension will expose compatible installed adapters through its node interface.

Mosel's internal representation will not be restricted to the anatomical landmarks supported by OpenPose.

Where the internal representation contains additional anatomical information that cannot be expressed in the target output format, the adapter will map or exclude that information as appropriate.

The original Mosel pose must remain unchanged during output conversion.

This will allow the internal representation and construction methods to remain independent of the capabilities and limitations of individual image-generation systems.

## 10. Community Development and Extensibility

Mosel is intended to support independent development and community contributions.

Its modular architecture will allow contributors to develop and distribute alternative implementations without requiring every contribution to become part of the official project.

Potential community contributions include:

- Alternative language models.
- Fine-tuned or specialised Mosel LLMs.
- Complete Mosel forks.
- Additional pose libraries.
- Detailed anatomical components.
- Independent output adapters.
- Alternative ComfyUI integrations.

Community developers may modify or extend the architecture according to their own requirements, provided their components implement the necessary compatibility interfaces when intended for use with other Mosel components.

Compatibility between Mosel Core versions, language models, pose libraries and output adapters will need to be defined and maintained.

These mechanisms will allow users to choose the implementations and extensions that best suit their hardware and intended workflows.

## 11. Future Extensibility

Although the initial implementation is restricted to two-dimensional skeletal construction, the architecture should avoid unnecessary assumptions that would prevent future expansion.

Potential future development includes:

- More detailed anatomical representations.
- Additional skeletal output formats.
- Three-dimensional skeletal representations.
- Spatial reasoning involving relationships between characters and objects.
- Compatibility with future animation and video-generation workflows.

These possibilities are architectural considerations rather than requirements of the initial implementation.

Any future expansion will depend on the demonstrated capabilities of the initial system, technical feasibility and available computational resources.

## 12. Architectural Specifications

The following documents will define the individual components and their technical requirements in greater detail.

| Document | Responsibility |
|---|---|
| Anatomical Representation | Internal anatomical hierarchy, landmarks and attachment relationships. |
| Coordinate System | Coordinate definitions, positioning and orientation. |
| Pose Library Design | Storage, organisation and metadata of complete-body templates and anatomical components. |
| Pose Construction | Retrieval, integration, modification and procedural construction of poses. |
| Output Compatibility | Export formats, adapters and external application integration. |
| Validation and Testing | Structural checks, compatibility and pose evaluation. |
| Software Architecture | Implementation structure, inference runtime, dependencies, model loading and software interfaces. |

## 13. Design Status

This document describes the proposed architecture and intended design principles.

The separation between Mosel Core, language models, pose libraries, output adapters and ComfyUI integration establishes the intended modular architecture.

Individual components and implementation methods remain subject to further investigation and refinement.

Architectural decisions will be documented in their respective specifications before implementation.
