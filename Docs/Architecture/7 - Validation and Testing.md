# 07 - Validation and Testing

## 1. Purpose

This document defines how Mosel evaluates the correctness, reliability and performance of its pose generation system.

Validation is divided into two equally important categories:

1. **Technical Correctness:** Determines whether the generated pose is structurally valid and anatomically consistent.
2. **Intended-Scene Correctness:** Determines whether the generated pose fulfils the user's instructions.

These categories are evaluated independently. A successful result in one category cannot compensate for failure in the other.

The validation framework is intended to identify errors, measure improvements and provide consistent evaluation criteria for future development.

## 2. Technical Correctness

Technical correctness evaluates the structural and anatomical validity of Mosel's internal pose representation.

It does not determine whether the pose matches the user's requested scene.

### 2.1 Skeleton Completeness

Checks whether all landmarks required by the selected canonical skeleton are present.

Examples:
- Required head and body landmarks.
- Required left and right limb landmarks.
- Required joint positions.

Missing landmarks should generate a warning rather than automatically rejecting the pose.

Some perspectives may obscure landmarks or make certain body parts unavailable. The system should account for these limitations.

For a future 3D representation, skeleton completeness should become a mandatory requirement because the representation is expected to describe the complete spatial structure.

### 2.2 Joint Connectivity 

Checks whether the landmarks and connections match the skeleton definition and version referenced by the pose.

Examples:
- Shoulder → Elbow → Wrist.
- Hip → Knee → Ankle.

Incorrect connections or structural relationships constitute a validation failure.

This is a mandatory check.

### 2.3 Coordinate Validity

Checks whether landmark coordinates conform to Mosel's defined coordinate system.

Examples:
- Coordinates contain valid numerical values.
- Coordinates follow the permitted ranges.
- Required coordinate values are present.
- Coordinate transformations are applied consistently.

Invalid or malformed coordinate data constitutes a validation failure.

This is a mandatory check.

### 2.4 Anatomical Consistency

Checks whether the arrangement of landmarks is consistent with the anatomical constraints defined by Mosel.

Examples:
- Limb configurations.
- Joint positioning.
- Body proportions.
- Anatomical relationships between connected landmarks.

For the initial 2D implementation, anatomical inconsistencies generate warnings rather than automatic failures.

Two-dimensional perspective can distort apparent proportions and joint relationships. A pose that appears unusual in 2D may still represent a valid physical configuration.

This check should be reassessed when Mosel develops a 3D representation.

### 2.5 Component Compatibility

Checks whether reusable pose components can be combined without introducing conflicts.

Examples:
- Two components attempting to control the same joint.
- Incompatible component configurations.
- Conflicting contact points.
- Unresolved modification priorities.

During the initial testing phase, Mosel should report detected conflicts and provide reasoning.

As the system improves, increasingly capable models may be introduced to resolve conflicts and make appropriate construction decisions.

### 2.6 Original Library Pose Preservation

Checks whether the original pose stored in the library remains unchanged when retrieved or modified.

All modifications must operate on temporary copies rather than directly altering the original library entry.

Examples:
- Retrieving a pose must not change its stored coordinates.
- Applying a component must not overwrite the original pose.
- Temporary scaling and positioning must not modify the source entry.

Any unintended modification to the original library pose constitutes a validation failure.

This is a mandatory check.

### 2.7 Temporary Adjusted Pose Integrity

Checks whether modifications to a temporary pose introduce unintended changes to other body regions.

Unlike original library pose preservation, this check does not automatically reject changes outside the explicitly requested joints.

The human body is dynamic, and modifications may require compensatory movement elsewhere.

For example, raising both arms to carry a heavy object may reasonably require bending the knees or adjusting the torso.

Unexpected changes should generate warnings and be reported. The system should distinguish potentially necessary compensatory movement from unexplained modifications where possible.

## 3. Intended-Scene Correctness

Intended-scene correctness evaluates whether the generated pose fulfils the user's requested scene.

It is assessed independently from technical correctness.

### 3.1 Requirement Extraction

Mosel interprets the original natural-language prompt and converts it into structured requirements.

Evaluation must consider both:

- The original natural-language prompt.
- The structured requirements extracted by Mosel.

This distinction allows testing to identify whether an error originated during language interpretation or pose construction.

### 3.2 Requirement Classification

Requirements should be classified into three categories:

**Mandatory Requirements**

Explicit instructions that must be fulfilled.

Examples:
- Character must be sitting.
- Right arm must be raised.
- Both legs must be crossed.

**Preferences**

Desirable characteristics that influence pose selection but are not essential.

Examples:
- Relaxed posture.
- Slightly turned torso.
- Natural-looking arm placement.

**Unresolved Requirements**

Instructions that Mosel cannot confidently interpret or satisfy.

These should be reported rather than silently ignored.

### 3.3 Requirement-Level Evaluation

Each requirement should be evaluated independently.

For example, consider:

"A woman sitting on a chair, with crossed legs and her right arm resting on a table."

The evaluation would contain:

| Requirement | Result |
|---|---|
| Sitting on a chair | Pass / Fail |
| Legs crossed | Pass / Fail |
| Right arm resting on table | Pass / Fail |

This provides measurable information about which instructions were successfully fulfilled.

### 3.4 Partial Success and Failure

Mosel must distinguish between execution status and overall task success.

| Execution Status | Meaning | Overall Result |
|---|---|---|
| Success | All mandatory requirements fulfilled | Pass |
| Partial Success | Some requirements fulfilled, others unmet | Fail |
| Failure | No usable result or fundamental execution failure | Fail |

A partially successful result must include logged reasoning explaining:

- Which requirements were fulfilled.
- Which requirements were not fulfilled.
- Why they were not fulfilled, where known.
- Whether the issue originated during interpretation, retrieval or construction.

Failure to satisfy an optional preference does not automatically constitute task failure.

## 4. Evaluation Metrics

Technical correctness and intended-scene correctness must be measured independently.

### 4.1 Technical Correctness

Records whether the pose passes mandatory technical checks and identifies warnings.

Results should include:
- Mandatory validation failures.
- Non-critical warnings.
- Component conflicts.
- Source preservation results.
- Anatomical consistency warnings.

### 4.2 Intended-Scene Correctness

Records the percentage of requirements successfully fulfilled.

\[
\text{Requirement Fulfilment (\%)} =
\frac{\text{Requirements Fulfilled}}
{\text{Requirements Evaluated}}
\times 100
\]

Mandatory requirements and preferences should be reported separately.

A high fulfilment percentage does not override an unmet mandatory requirement.

### 4.3 Independent Results

The two evaluation categories must remain separate.

A technically correct pose may fail intended-scene evaluation, while a pose that appears to fulfil the requested scene may fail technical validation.

Neither result should conceal the other.

## 5. Compensatory Movement and Model-Assisted Reasoning

Mosel should recognise that modifying one body region may require adjustments elsewhere.

For the initial implementation, compensatory movement should primarily rely on predefined anatomical rules.

This provides predictable behaviour while keeping computational requirements low.

As the system develops, additional replaceable models may be introduced to improve:

- Compensatory movement.
- Anatomical reasoning.
- Pose refinement.
- Complex spatial relationships.

These models should remain optional components rather than mandatory dependencies.

All generated adjustments remain subject to Mosel's validation framework.

## 6. Adapter Validation

Adapters are responsible for validating their own conversion processes.

Adapter validation is separate from Mosel Core's internal pose validation.

It includes:

- Input representation validation.
- Conversion validation.
- Output format validation.
- Compatibility checks.
- Conversion reporting.

Adapter failures must be reported through the established adapter reporting interface and recorded in the ComfyUI log.

A successful adapter conversion does not establish that the original pose was technically or semantically correct.

## 7. Repeatability and Regression Testing

Mosel should maintain a standardised test set within its GitHub repository.

The test set will provide consistent evaluation cases for contributors and developers.

It should contain:

- Standardised natural-language prompts.
- Expected structured requirements.
- Reference poses or expected pose characteristics.
- Expected technical validation outcomes.
- Expected intended-scene evaluation outcomes.
- Known edge cases.
- Known failure scenarios.

### 7.1 Regression Testing

Whenever Mosel Core, an interpretation model, a pose library component or an adapter is updated, relevant tests should be repeated.

Results should be compared against previous versions to identify:

- Improvements.
- Regressions.
- Newly introduced failures.
- Changes in interpretation.
- Changes in pose construction.
- Changes in conversion behaviour.

### 7.2 Reproducibility

Where possible, testing should record:

- Mosel version.
- Model and model version.
- Pose library version.
- Adapter and adapter version.
- Configuration settings.
- Original prompt.
- Structured requirements.
- Random seed, where applicable.
- Validation results.

This allows developers to reproduce and investigate reported issues.

## 8. Development and Testing Priorities

Initial validation should focus on establishing reliable, deterministic checks before introducing more advanced model-assisted reasoning.

Recommended priorities:

1. Implement mandatory structural and coordinate validation.
2. Implement source pose preservation checks.
3. Implement component conflict reporting.
4. Implement intended-scene requirement evaluation.
5. Establish conversion validation for the initial OpenPose adapter.
6. Create the standardised GitHub test set.
7. Introduce regression testing.
8. Gradually introduce model-assisted compensatory movement and conflict resolution.

## 9. Design Principles

The validation framework follows these principles:

1. **Equal importance:** Technical correctness and intended-scene correctness are equally important.
2. **Independent evaluation:** Neither category can compensate for failure in the other.
3. **Transparent reporting:** Validation failures, warnings and unresolved requirements must be reported.
4. **Source preservation:** Original library poses must never be unintentionally modified.
5. **Adaptive construction:** Temporary poses may undergo compensatory movement when appropriate.
6. **Modularity:** Additional models may improve reasoning without becoming mandatory dependencies.
7. **Reproducibility:** Standardised testing must allow developers to compare results across versions.
8. **Extensibility:** Validation must evolve alongside Mosel's anatomical representation and supported output formats.
