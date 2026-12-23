# Mosel — Architecture Overview

## 1. Purpose

This document outlines the proposed software architecture of Mosel (Model and Muse).

Mosel is an independent applied AI engineering project investigating the automated construction of human skeletal poses from natural-language descriptions.

The architecture is designed to support the interpretation, retrieval, modification and eventual procedural construction of skeletal poses through a modular system.

The initial implementation will focus on two-dimensional pose representations compatible with OpenPose and Stable Diffusion ControlNet.

The system is intended to remain computationally accessible on consumer-grade hardware while allowing future expansion beyond its initial implementation.

## 2. Architectural Objectives

The architecture is guided by the following objectives:

- **Modularity:** Separate language interpretation, pose retrieval, construction, validation and output generation into distinct components.
- **Format independence:** Maintain an internal skeletal representation that is independent of external pose formats such as OpenPose.
- **Extensibility:** Allow additional anatomical landmarks and skeletal information to be introduced without requiring a complete redesign.
- **Computational efficiency:** Prioritise lightweight language models, structured data and geometric operations over computationally expensive generative processes where practical.
- **Reusability:** Allow stored pose templates and components to be reused across different pose-construction tasks.
- **Compatibility:** Support integration with existing image-generation systems through dedicated output interfaces.
- **Incremental development:** Establish reliable pose retrieval before introducing more complex pose-adjustment and procedural construction capabilities.

## 3. High-Level System Architecture

Mosel is proposed as a modular pipeline consisting of the following components:

1. **Input and Language Interpretation:** Processes natural-language descriptions and extracts relevant pose requirements using a lightweight language model.
2. **Pose Retrieval:** Matches the interpreted requirements against stored pose templates and reusable skeletal configurations.
3. **Pose Construction:** Combines and modifies retrieved configurations to satisfy the interpreted requirements.
4. **Internal Pose Representation:** Maintains the constructed skeleton using Mosel's own anatomical and coordinate definitions.
5. **Validation:** Checks the resulting configuration for structural consistency and anatomical plausibility.
6. **Output Adapter:** Converts the validated internal representation into a format supported by the target application.

These components are logically separated so that individual methods and implementations can be changed without requiring the entire system to be redesigned.

## 4. Language Interpretation

Language interpretation will initially be handled by a lightweight language model.

Its primary responsibility will be to identify relevant phrases and characteristics within a natural-language description and translate them into structured search requirements for the pose library.

For example, a description containing a person sitting, leaning forward and extending an arm could be interpreted as a request for a sitting pose with a forward-leaning torso and an extended arm configuration.

The language model will initially focus on matching descriptions to predefined pose categories, configurations and identifiers rather than directly generating skeletal coordinates.

This separation will allow the language interpretation and pose retrieval systems to be developed and evaluated independently of the more complex pose-construction functionality.

The language interpretation component should also remain modular so that alternative models or interpretation methods can be introduced in the future.

## 5. Internal Representation and External Compatibility

A fundamental architectural principle is the separation of Mosel's internal skeletal representation from the formats required by external applications.

Mosel should not be restricted internally to the anatomical landmarks supported by its initial output format.

Its internal representation may contain additional joints, anatomical relationships and positional information that are not supported by the current target image-generation model.

For the initial implementation, the output adapter will translate the internal representation into an OpenPose-compatible two-dimensional skeleton.

Unsupported information will be excluded or appropriately mapped during export, while remaining available within Mosel's internal representation.

This approach is intended to preserve the possibility of supporting alternative skeletal formats and more detailed spatial representations in future development.

## 6. Pose Library

The pose library will serve as a structured repository of reusable skeletal configurations.

It is proposed to contain:

- Complete skeletal pose templates.
- Reusable anatomical or limb configurations.
- Metadata describing pose categories, orientations and characteristics.
- Definitions of skeletal joints and their relationships.

Complete pose templates will be prioritised during initial development, providing the system with established configurations for common human actions and positions.

Reusable anatomical components will allow individual body configurations to be incorporated into or substituted within existing templates.

The library will be independent of the software components responsible for retrieving and modifying its contents.

This separation will allow pose data to be expanded, edited and reused without requiring changes to the underlying software.

## 7. Pose Construction Methodology

Mosel will initially prioritise retrieving existing skeletal configurations rather than constructing every pose from scratch.

Its intended development will follow several stages:

1. **Template retrieval:** Identify and retrieve the closest matching complete pose.
2. **Component retrieval:** Retrieve compatible anatomical or limb configurations when additional detail is required.
3. **Procedural adjustment:** Modify individual joint positions and orientations to better satisfy the interpreted description.
4. **Procedural construction:** Eventually construct new skeletal configurations using Mosel's internal anatomical representation and geometric constraints when suitable library configurations are unavailable.

The internal anatomical representation will provide the structural knowledge required to construct and modify poses without relying entirely on predefined templates.

However, library retrieval will remain the preferred approach where suitable configurations are available, reducing unnecessary computational complexity.

The more advanced construction capabilities will be introduced incrementally after the reliability of the retrieval system has been established.

## 8. Output and Integration

The initial output target is OpenPose-compatible skeletal guidance for integration with Stable Diffusion 1.5 and OpenPose ControlNet.

Output generation will be handled through a dedicated adapter rather than being embedded within the core pose-construction system.

This will allow the internal representation and construction methods to remain independent of the capabilities and limitations of the image-generation model.

## 9. Future Extensibility

Although the initial implementation is restricted to two-dimensional skeletal construction, the architecture should avoid unnecessary assumptions that would prevent future expansion.

Potential future development includes:

- More detailed anatomical representations.
- Additional skeletal output formats.
- Three-dimensional skeletal representations.
- Spatial reasoning involving relationships between characters and objects.
- Compatibility with future animation and video-generation workflows.

These possibilities are architectural considerations rather than requirements of the initial implementation.

Any future expansion will depend on the demonstrated capabilities of the initial system, technical feasibility and available computational resources.

## 10. Architectural Specifications

The following documents will define the individual components and their technical requirements in greater detail:

| Document | Responsibility |
|---|---|
| Anatomical Representation | Internal skeletal structure and anatomical landmarks. |
| Coordinate System | Coordinate definitions, positioning and orientation. |
| Pose Library Design | Storage, organisation and metadata of pose templates. |
| Pose Construction | Retrieval, modification and combination of poses. |
| Output Compatibility | Export formats and external application integration. |
| Validation and Testing | Structural checks and pose evaluation. |
| Software Architecture | Implementation structure, dependencies and software interfaces. |

## 11. Design Status

This document describes the proposed architecture and intended design principles.

Individual components and implementation methods remain subject to further investigation and refinement. Architectural decisions will be documented in their respective specifications before implementation.
