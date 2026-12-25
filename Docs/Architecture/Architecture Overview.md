# Mosel — Architecture Overview

## 1. Purpose

This document outlines the proposed software architecture of Mosel (Model and Muse).

Mosel is an independent applied AI engineering project investigating the automated construction of human skeletal poses from natural-language descriptions.

The architecture is designed to support the interpretation, retrieval, modification and construction of skeletal poses through a modular system, with an initial focus on two-dimensional pose representations compatible with OpenPose and Stable Diffusion ControlNet.

**Mosel is designed to run inside ComfyUI.** ComfyUI provides the host environment in which Mosel, its supporting components and its output adapters are loaded and used. Mosel is not intended to operate as a separate external service that ComfyUI simply sends requests to.

The system is intended to remain computationally accessible on consumer-grade hardware while allowing alternative language models, community-developed components and additional output formats to be supported.

## 2. Architectural Objectives

The architecture is guided by the following objectives:

- **Modularity:** Separate language interpretation, pose retrieval, construction, validation and output generation into distinct components.
- **ComfyUI integration:** Host Mosel and its adapters within ComfyUI, allowing them to participate directly in ComfyUI workflows.
- **Replaceability:** Allow the language model and output adapters to be replaced independently without requiring the entire system to be redesigned.
- **Format independence:** Maintain an internal anatomical representation that is independent of external pose formats such as OpenPose.
- **Hierarchical representation:** Separate simplified complete-body templates from more detailed, independently reusable anatomical components.
- **Extensibility:** Allow additional anatomical landmarks and skeletal information to be introduced without requiring a complete redesign.
- **Computational efficiency:** Prioritise library retrieval and geometric operations over computationally expensive generative processes where practical.
- **Reusability:** Allow complete-body templates and detailed anatomical components to be stored and reused across different pose-construction tasks.
- **Compatibility:** Support integration with existing image-generation systems through dedicated output adapters.

## 3. High-Level System Architecture

Mosel operates within ComfyUI as a modular system. Its intended workflow is:

**Prompt UI → Mosel → Output Adapter → OpenPose Output**

The workflow consists of the following stages:

1. **Prompt Interface:** Receives natural-language instructions from a user through ComfyUI or from an external application through an API, such as SillyTavern.
2. **Mosel:** Interprets the request, retrieves suitable poses and anatomical components, adjusts the resulting configuration and validates the constructed pose.
3. **Output Adapter:** Receives Mosel's validated internal representation and converts it into the format supported by that adapter.
4. **Output:** Produces the corresponding guidance representation, initially an OpenPose-compatible output for use with ControlNet.

### 3.1 ComfyUI as the Host Environment

ComfyUI is the environment in which Mosel is installed, loaded and executed.

Mosel is intended to be provided as a loadable system within ComfyUI. Its internal implementation may consist of several cooperating parts:

- A language model used for natural-language interpretation.
- Mosel Core, responsible for pose retrieval, construction, adjustment and validation.
- The pose library and its associated data.
- The runtime and integration code required to make these components work within ComfyUI.

These parts form the Mosel system, rather than being separate external services.

ComfyUI integration will provide the necessary workflow nodes and interfaces for users to load and use Mosel. The exact division of functionality between nodes and internal modules will be defined in the Software Architecture specification.

### 3.2 Language Model and Mosel Core

The language model and Mosel Core have separate responsibilities.

**Language Model**

The language model interprets natural-language requests and converts them into structured pose requirements.

It is intended to be replaceable. Users and community developers may provide alternative compatible models, including fine-tuned models or models distributed in formats such as GGUF.

A compatible inference runtime must execute the selected model within the ComfyUI-hosted system.

**Mosel Core**

Mosel Core handles the actual pose-processing operations:

- Searching the pose library.
- Retrieving complete-body templates and anatomical components.
- Combining compatible components.
- Adjusting joint positions and relationships.
- Applying construction constraints.
- Validating the resulting pose.

The Core should not depend on one particular language model. Replacing the interpretation model should not require rebuilding the pose library or rewriting the core construction system.

### 3.3 Independently Loadable Output Adapters

Output adapters are separate components that users can install and load independently within ComfyUI.

Each adapter is responsible for one designated output format or target. For example, the initial OpenPose adapter will convert Mosel's internal anatomical representation into an OpenPose-compatible output.

Adapters are not intended to be bundled into Mosel Core or required to be installed as part of the core system.

Users can install only the adapters they need. Community developers may create and distribute additional adapters independently.

This separation allows Mosel's internal representation and construction methods to remain independent of the capabilities and limitations of individual output formats.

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

It is proposed to contain:

- Complete-body pose templates.
- Detailed anatomical components.
- Definitions of skeletal landmarks and their relationships.
- Attachment definitions describing how detailed components connect to the primary skeletal structure.
- Metadata describing pose categories, orientations and characteristics.

Complete-body templates will be prioritised during the initial implementation.

Detailed anatomical components will provide additional functionality as the retrieval and construction systems develop.

The library will remain independent of the software components responsible for retrieving and modifying its contents.

This separation will allow anatomical data to be expanded, edited and reused without requiring changes to the underlying software.

## 6. Language Interpretation and Pose Retrieval

Mosel will use a lightweight, replaceable language model to interpret natural-language descriptions and translate them into structured pose requirements.

Rather than directly generating skeletal coordinates, the language model will identify relevant actions, body positions, orientations and anatomical requirements.

These interpretations will be converted into structured identifiers and attributes that can be used by Mosel Core.

For example, a description of a person sitting while reaching towards an object may be interpreted as:

- A seated complete-body template.
- A forward-leaning torso configuration.
- An extended reaching arm component.
- A relevant hand configuration, where required.

Mosel Core will use these structured requirements to search the pose library for suitable configurations.

The language interpretation model and pose retrieval system will remain separate components. This will allow the interpretation model to be modified or replaced without requiring changes to the library itself.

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

Constructed skeletal configurations will undergo validation before being passed to an output adapter.

Validation will investigate:

- Structural consistency.
- Anatomical connectivity.
- Compatibility between attached components.
- Joint positioning and alignment.
- Anatomical plausibility.
- Completeness of required skeletal information.

The validation system will operate on Mosel's internal representation rather than relying exclusively on the requirements of its output format.

This allows the same validated internal pose to be used by different output adapters without making the core validation system dependent on a particular target format.

Detailed validation methods and testing procedures will be defined in the Validation and Testing specification.

## 9. Output and Integration

The initial output target is OpenPose-compatible skeletal guidance for integration with Stable Diffusion 1.5 and OpenPose ControlNet.

Output generation will be handled through a dedicated adapter that is installed and loaded separately within ComfyUI.

The adapter will receive Mosel's internal anatomical representation and convert it into the target format. The adapter may map, transform or exclude information that cannot be expressed in the target format.

Mosel's internal representation will not be restricted to the anatomical landmarks supported by OpenPose.

The initial integration is intended to support the following workflow:

1. A user enters a prompt through ComfyUI, or an external application submits a request through an API.
2. Mosel interprets the request and constructs a suitable pose.
3. The selected output adapter converts the pose into the required representation.
4. The resulting OpenPose-compatible output can be connected to OpenPose ControlNet within the ComfyUI workflow.

This design keeps pose construction independent of the output format and allows additional adapters to be developed without modifying Mosel Core.

## 10. Future Extensibility

Although the initial implementation is restricted to two-dimensional skeletal construction, the architecture should avoid unnecessary assumptions that would prevent future expansion.

Potential future development includes:

- More detailed anatomical representations.
- Additional skeletal output formats.
- Three-dimensional skeletal representations.
- Spatial reasoning involving relationships between characters and objects.
- Compatibility with future animation and video-generation workflows.

The modular architecture also allows alternative language models, community-developed model variants and independently developed output adapters to be introduced over time.

These possibilities are architectural considerations rather than requirements of the initial implementation.

Any future expansion will depend on the demonstrated capabilities of the initial system, technical feasibility and available computational resources.

## 11. Architectural Specifications

The following documents will define the individual components and their technical requirements in greater detail:

| Document | Responsibility |
|---|---|
| Anatomical Representation | Internal anatomical hierarchy, landmarks and attachment relationships. |
| Coordinate System | Coordinate definitions, positioning and orientation. |
| Pose Library Design | Storage, organisation and metadata of complete-body templates and anatomical components. |
| Pose Construction | Retrieval, integration, modification and procedural construction of poses. |
| Output Compatibility | Output adapters, format conversion and external application integration. |
| Validation and Testing | Structural checks and pose evaluation. |
| Software Architecture | ComfyUI integration, component loading, runtime dependencies, software structure and interfaces. |

## 12. Design Status

This document describes the proposed architecture and intended design principles.

The overall hosting model is ComfyUI-based, with Mosel and output adapters operating as independently loadable components within that environment.

Individual components and implementation methods remain subject to further investigation and refinement. Architectural decisions will be documented in their respective specifications before implementation.
