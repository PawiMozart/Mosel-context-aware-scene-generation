# Mosel — Architecture Overview

## 1. Purpose

This document outlines the proposed software architecture of Mosel (Model and Muse).

Mosel is an independent applied AI engineering project investigating the automated construction of human skeletal poses from natural-language descriptions.

The architecture is designed to support the retrieval, modification and construction of skeletal poses through a modular system, with an initial focus on two-dimensional pose representations compatible with OpenPose and Stable Diffusion ControlNet.

The system is intended to remain computationally accessible on consumer-grade hardware while allowing future expansion beyond its initial implementation.

## 2. Architectural Objectives

The architecture is guided by the following objectives:

- **Modularity:** Separate pose interpretation, retrieval, construction, validation and output generation into distinct components.
- **Format independence:** Maintain an internal skeletal representation that is independent of external pose formats such as OpenPose.
- **Extensibility:** Allow additional anatomical landmarks and skeletal information to be introduced without requiring a complete redesign.
- **Computational efficiency:** Prioritise lightweight data structures and geometric operations over computationally expensive generative processes where practical.
- **Reusability:** Allow stored pose templates and components to be reused across different pose-construction tasks.
- **Compatibility:** Support integration with existing image-generation systems through dedicated output interfaces.

## 3. High-Level System Architecture

Mosel is proposed as a modular pipeline consisting of the following components:

1. **Input and Interpretation:** Processes natural-language descriptions and extracts relevant pose requirements.
2. **Pose Retrieval:** Searches the pose library for suitable templates and reusable skeletal configurations.
3. **Pose Construction:** Modifies and combines retrieved configurations to satisfy the interpreted requirements.
4. **Internal Pose Representation:** Maintains the constructed skeleton using Mosel's own anatomical and coordinate definitions.
5. **Validation:** Checks the resulting configuration for structural consistency and anatomical plausibility.
6. **Output Adapter:** Converts the validated internal representation into a format supported by the target application.

These components are logically separated so that individual methods and implementations can be changed without requiring the entire system to be redesigned.

## 4. Internal Representation and External Compatibility

A fundamental architectural principle is the separation of Mosel's internal skeletal representation from the formats required by external applications.

Mosel should not be restricted internally to the anatomical landmarks supported by its initial output format.

Its internal representation may contain additional joints, anatomical relationships and positional information that are not supported by the current target image-generation model.

For the initial implementation, the output adapter will translate the internal representation into an OpenPose-compatible two-dimensional skeleton.

Unsupported information will be excluded or appropriately mapped during export, while remaining available within Mosel's internal representation.

This approach is intended to preserve the possibility of supporting alternative skeletal formats and more detailed spatial representations in future development.

## 5. Pose Library

The pose library will serve as a structured repository of reusable skeletal configurations.

It is proposed to contain:

- Complete skeletal pose templates.
- Reusable anatomical or limb configurations.
- Metadata describing pose categories, orientations and characteristics.
- Definitions of skeletal joints and their relationships.

The library will be independent of the software components responsible for retrieving and modifying its contents.

This separation will allow pose data to be expanded, edited and reused without requiring changes to the underlying software.

## 6. Pose Construction Methodology

The initial system will investigate a library-based approach to pose construction.

Rather than requiring a generative model to produce every skeletal configuration from scratch, Mosel will retrieve existing templates and modify their joint positions according to the interpreted natural-language description.

The construction process may involve:

- Selecting an appropriate base pose.
- Adjusting individual joint positions.
- Modifying limb orientations.
- Combining compatible anatomical configurations.
- Applying geometric constraints to maintain structural consistency.

The exact construction and adjustment methods will be defined in the Pose Construction specification.

## 7. Output and Integration

The initial output target is OpenPose-compatible skeletal guidance for integration with Stable Diffusion 1.5 and OpenPose ControlNet.

Output generation will be handled through a dedicated adapter rather than being embedded within the core pose-construction system.

This will allow the internal representation and construction methods to remain independent of the capabilities and limitations of the image-generation model.

## 8. Future Extensibility

Although the initial implementation is restricted to two-dimensional skeletal construction, the architecture should avoid unnecessary assumptions that would prevent future expansion.

Potential future development includes:

- More detailed anatomical representations.
- Additional skeletal output formats.
- Three-dimensional skeletal representations.
- Spatial reasoning involving relationships between characters and objects.
- Compatibility with future animation and video-generation workflows.

These possibilities are architectural considerations rather than requirements of the initial implementation.

Any future expansion will depend on the demonstrated capabilities of the initial system, technical feasibility and available computational resources.

## 9. Architectural Specifications

The following documents will define the individual components and their technical requirements in greater detail:

| Document                  | Responsibility                                                  |
| ------------------------- | --------------------------------------------------------------- |
| Anatomical Representation | Internal skeletal structure and anatomical landmarks.           |
| Coordinate System         | Coordinate definitions, positioning and orientation.            |
| Pose Library Design       | Storage, organisation and metadata of pose templates.           |
| Pose Construction         | Retrieval, modification and combination of poses.               |
| Output Compatibility      | Export formats and external application integration.            |
| Validation and Testing    | Structural checks and pose evaluation.                          |
| Software Architecture     | Implementation structure, dependencies and software interfaces. |

## 10. Design Status

This document describes the proposed architecture and intended design principles.

Individual components and implementation methods remain subject to further investigation and refinement. Architectural decisions will be documented in their respective specifications before implementation.
