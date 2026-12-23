# Mosel — Architecture Overview

## 1. Purpose

This document outlines the proposed software architecture of Mosel (Model and Muse).

Mosel is an independent applied AI engineering project investigating the automated construction of human skeletal poses from natural-language descriptions.

The architecture is designed to support the interpretation, retrieval, modification and construction of skeletal poses through a modular system, with an initial focus on two-dimensional pose representations compatible with OpenPose and Stable Diffusion ControlNet.

The system is intended to remain computationally accessible on consumer-grade hardware while allowing future expansion beyond its initial implementation.

## 2. Architectural Objectives

The architecture is guided by the following objectives:

- **Modularity:** Separate language interpretation, pose retrieval, construction, validation and output generation into distinct components.
- **Format independence:** Maintain an internal anatomical representation that is independent of external pose formats such as OpenPose.
- **Hierarchical representation:** Separate simplified complete-body templates from more detailed, independently reusable anatomical components.
- **Extensibility:** Allow additional anatomical landmarks and skeletal information to be introduced without requiring a complete redesign.
- **Computational efficiency:** Prioritise library retrieval and geometric operations over computationally expensive generative processes where practical.
- **Reusability:** Allow complete-body templates and detailed anatomical components to be stored and reused across different pose-construction tasks.
- **Compatibility:** Support integration with existing image-generation systems through dedicated output interfaces.

## 3. High-Level System Architecture

Mosel is proposed as a modular pipeline consisting of the following components:

1. **Input and Language Interpretation:** Processes natural-language descriptions and extracts relevant pose requirements using a lightweight language model.
2. **Pose Retrieval:** Searches the pose library for suitable complete-body templates and reusable anatomical components.
3. **Pose Construction:** Combines retrieved configurations and modifies their joint positions according to the interpreted requirements.
4. **Internal Anatomical Representation:** Maintains the constructed skeleton using Mosel's own anatomical hierarchy, joint definitions and coordinate system.
5. **Validation:** Checks the resulting configuration for structural consistency and anatomical plausibility.
6. **Output Adapter:** Converts the validated internal representation into a format supported by the target application.

These components are logically separated so that individual methods and implementations can be changed without requiring the entire system to be redesigned.

## 4. Internal Anatomical Representation

A fundamental architectural principle is the separation of Mosel's internal anatomical representation from the formats required by external applications.

Mosel will use a hierarchical anatomical representation consisting of two primary levels:

### 4.1 Complete-Body Templates

Complete-body templates provide the simplified skeletal structure used to establish the overall body configuration.

They contain the primary anatomical landmarks required to represent whole-body positioning, including:

- Head.
- Neck.
- Sternum.
- Spine
- Tailbone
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

- **Face:** Detailed facial landmarks and features.
- **Hands:** Palm structure and hand positioning.
- **Fingers:** Individual finger landmarks and joint positions.
- **Feet:** Detailed foot structure and positioning.
- **Toes:** Individual toe landmarks and joint positions.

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

Mosel will use a lightweight language model to interpret natural-language descriptions and translate them into structured pose requirements.

Rather than directly generating skeletal coordinates, the language model will identify relevant actions, body positions, orientations and anatomical requirements.

These interpretations will be converted into structured identifiers and attributes that can be used by the pose retrieval system.

For example, a description of a person sitting while reaching towards an object may be interpreted as:

- A seated complete-body template.
- A forward-leaning torso configuration.
- An extended reaching arm component.
- A relevant hand configuration, where required.

The retrieval system will use these structured requirements to search the pose library for suitable configurations.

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

Constructed skeletal configurations will undergo validation before being exported to external applications.

Validation will investigate:

- Structural consistency.
- Anatomical connectivity.
- Compatibility between attached components.
- Joint positioning and alignment.
- Anatomical plausibility.
- Completeness of required skeletal information.

The validation system will operate on Mosel's internal representation rather than relying exclusively on the requirements of its output format.

Detailed validation methods and testing procedures will be defined in the Validation and Testing specification.

## 9. Output and Integration

The initial output target is OpenPose-compatible skeletal guidance for integration with Stable Diffusion 1.5 and OpenPose ControlNet.

Output generation will be handled through a dedicated adapter rather than being embedded within the core pose-construction system.

Mosel's internal representation will not be restricted to the anatomical landmarks supported by OpenPose.

Where the internal representation contains additional anatomical information that cannot be expressed in the target output format, the adapter will map or exclude that information as appropriate.

This will allow the internal representation and construction methods to remain independent of the capabilities and limitations of the image-generation model.

## 10. Future Extensibility

Although the initial implementation is restricted to two-dimensional skeletal construction, the architecture should avoid unnecessary assumptions that would prevent future expansion.

Potential future development includes:

- More detailed anatomical representations.
- Additional skeletal output formats.
- Three-dimensional skeletal representations.
- Spatial reasoning involving relationships between characters and objects.
- Compatibility with future animation and video-generation workflows.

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
| Output Compatibility | Export formats and external application integration. |
| Validation and Testing | Structural checks and pose evaluation. |
| Software Architecture | Implementation structure, dependencies and software interfaces. |

## 12. Design Status

This document describes the proposed architecture and intended design principles.

Individual components and implementation methods remain subject to further investigation and refinement. Architectural decisions will be documented in their respective specifications before implementation.
