# Mosel — Future Development Roadmap

## Purpose

This document records potential future development directions for Mosel that extend beyond its initial research scope.

These ideas are exploratory and are not commitments to implement. They are documented to preserve architectural ideas that may become practical as the project develops and available hardware and resources improve.

---

## Current Project — 2D Natural Language to OpenPose

**Status:** Current development focus

The initial objective is to investigate how natural-language descriptions can be translated into OpenPose-compatible skeletal representations.

The system will investigate:
- Interpreting natural-language descriptions of human poses.
- Retrieving and modifying existing 2D pose templates.
- Generating or adjusting 2D skeletal keypoints.
- Producing OpenPose-compatible pose representations.
- Integrating generated poses with Stable Diffusion 1.5 and OpenPose ControlNet.
- Evaluating pose accuracy against manually constructed skeletal references.

The initial implementation will prioritise computational efficiency and compatibility with consumer-grade hardware.

---

## Future Direction 1 — 3D Pose Representation

**Status:** Long-term exploratory concept

### Objective

Investigate extending Mosel from two-dimensional skeletal representations to an internal three-dimensional articulated skeleton.

Rather than generating 3D poses entirely from scratch using a computationally expensive generative model, Mosel could retrieve existing configurations from a stored 3D pose library and procedurally modify them.

### Proposed Architecture

1. **3D Pose Library**
   - Store reusable 3D skeletal configurations.
   - Include complete poses such as sitting, standing, kneeling and lying down.
   - Potentially include reusable limb configurations and body orientations.

2. **Pose Retrieval**
   - Interpret the natural-language description.
   - Identify the closest matching pose or combination of pose components.

3. **Procedural Adjustment**
   - Modify joint positions and limb orientations.
   - Adjust body orientation and spatial relationships.
   - Apply geometric constraints to maintain plausible skeletal configurations.

4. **3D-to-2D Projection**
   - Project the resulting 3D skeleton into a two-dimensional representation.
   - Convert the projected skeleton into an OpenPose-compatible format.

5. **Image Generation Integration**
   - Pass the projected pose to an image-generation model through OpenPose ControlNet.
   - Allow the image-generation model to produce the character's appearance, anatomy, clothing and environment.

### Potential Advantages

- Reduces reliance on computationally expensive 3D pose-generation models.
- Shifts much of the storage requirement towards a local pose library.
- Allows depth and limb overlap to be considered before producing 2D pose guidance.
- Provides a potential foundation for more complex spatial reasoning.

### Technical Considerations

- Selecting a suitable 3D skeletal representation.
- Finding or creating an appropriate 3D pose library.
- Developing reliable pose retrieval and procedural adjustment methods.
- Maintaining anatomically plausible joint configurations.
- Determining how depth information can be preserved when projecting into 2D.
- Ensuring compatibility with existing 2D OpenPose-based image-generation workflows.

**Important limitation:** Standard OpenPose ControlNet receives 2D pose guidance, not the complete 3D skeleton. Some depth information may be reflected in the projection, but additional conditioning would be required to communicate depth relationships that a 2D skeleton cannot represent.

---

## Future Direction 2 — Expanded Spatial Reasoning

**Status:** Dependent on future 3D development

If a reliable 3D pose representation is achieved, investigate expanding Mosel's ability to interpret spatial relationships.

Potential capabilities include:
- Understanding which limbs are in front of or behind other limbs.
- Representing body orientation relative to objects.
- Improving interpretation of complex poses involving limb overlap.
- Supporting more precise spatial descriptions.

These capabilities are not part of the initial project scope.

---

## Future Direction 3 — Animation and Video Compatibility

**Status:** Long-term possibility

A structured 3D skeletal representation could provide a foundation for future animation-related applications.

Potential areas of investigation:
- Connecting sequential pose configurations.
- Maintaining skeletal continuity between poses.
- Representing movement over time.
- Exploring compatibility with video-generation workflows.

This is a potential extension rather than a current development objective. No video-generation functionality is planned for the initial implementation.
---
## Future Direction 4 - 3D Spatial Representation and Image Generation

Future development may investigate extending Mosel's internal skeletal representation into three-dimensional space.

A three-dimensional representation would allow Mosel to store and manipulate skeletal configurations using spatial coordinates, supporting more complex pose transformations, orientations and camera viewpoints.

However, representing poses in 3D does not guarantee that the target image-generation model can interpret three-dimensional information directly.

Potential development areas include:

- **3D-to-2D Projection:** Projecting three-dimensional skeletal configurations into camera-relative 2D representations for compatibility with existing pose-conditioning systems.
- **Spatial Conditioning:** Investigating additional conditioning methods, such as depth maps and normal maps, to communicate spatial information to image-generation models.
- **3D-Aware Image Generation:** Investigating image-generation models or conditioning architectures capable of interpreting three-dimensional spatial representations more directly.

The long-term objective is to allow Mosel to maintain an independent spatial representation while supporting different image-generation models according to their conditioning capabilities.

These possibilities are exploratory and will depend on the capabilities of existing models, technical feasibility and available computational resources.

---

## Development Principles

Future development should continue to follow these principles:

1. **Hardware accessibility:** Prefer efficient approaches that can operate on consumer-grade hardware.
2. **Modularity:** Keep pose interpretation, retrieval, adjustment and output generation as separable components.
3. **Incremental development:** Establish reliable 2D functionality before attempting more complex 3D representations.
4. **Compatibility:** Preserve compatibility with existing image-generation workflows wherever practical.
5. **Evidence-based expansion:** Only pursue future capabilities when their feasibility and usefulness can be demonstrated.

---

## Scope Reminder

The ideas in this roadmap do not change the current research scope.

The immediate priority remains developing and evaluating natural-language-to-2D-OpenPose generation. Three-dimensional pose representation, expanded spatial reasoning, animation and video compatibility are reserved for potential future development.
