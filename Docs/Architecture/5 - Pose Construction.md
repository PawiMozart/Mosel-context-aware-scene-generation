# 05 — Pose Construction

## 1. Purpose

Pose Construction defines how Mosel combines retrieved poses and reusable anatomical components to produce a pose that matches a user's requested scene.

Rather than constructing every pose from scratch, Mosel should prioritise retrieving existing poses and components, then modifying them as necessary.

However, retrieval and component-based construction should not be the only approaches investigated. Direct keypoint generation may provide an alternative when a suitable base pose cannot be found or when extensive modifications would be inefficient.

The construction system should be modular, configurable and computationally efficient, allowing it to operate on consumer-grade hardware while remaining flexible enough for more extensive construction when resources permit.

## 2. Construction Approaches

Mosel should investigate and support multiple approaches to pose construction.

### 2.1 Retrieval-Based Construction

Retrieval-based construction uses an existing pose as the starting point.

The general process is:

1. Interpret the user's request into structured requirements.
2. Retrieve a suitable base pose from the pose library.
3. Identify additional anatomical components that satisfy the user's requirements.
4. Combine the retrieved components with the base pose.
5. Apply geometric adjustments to satisfy the remaining requirements.
6. Validate the resulting pose.
7. Return the constructed pose or report any unresolved requirements.

This approach should be prioritised where suitable library content exists, as it reduces the amount of construction required.

### 2.2 Component Integration

Reusable anatomical components can be retrieved and incorporated into a base pose.

Components may represent modifications to specific anatomical regions, such as:

- Arm positions.
- Leg positions.
- Hand configurations.
- Head orientations.
- Other supported anatomical regions.

Components must define the anatomical regions and joints they affect, along with their coordinate data, reference configuration and compatibility requirements.

Component integration must account for existing pose geometry and the component's intended reference configuration.

### 2.3 Direct Keypoint Generation

Mosel should also investigate generating skeletal keypoints directly from structured requirements, without necessarily retrieving an existing base pose.

This approach may be useful when:

- No suitable base pose exists.
- The requested configuration differs substantially from available poses.
- Combining existing components would require extensive modifications.
- Direct generation offers a more efficient construction route.

Direct keypoint generation should be evaluated against retrieval-based construction using reliability, geometric accuracy, processing requirements and constraint satisfaction.

The two approaches should remain modular so that their effectiveness can be compared independently and potentially combined.

The preferred construction approach should be determined through experimentation rather than assumed in advance.

## 3. Requirements and Constraints

Pose construction requires a structured representation of the user's instructions.

Mosel must distinguish between requirements that must be satisfied and preferences that should be satisfied where possible.

### 3.1 Hard Requirements

Hard requirements are explicit conditions that the constructed pose must satisfy.

If a hard requirement cannot be satisfied, Mosel must identify it as unresolved rather than silently weakening or ignoring it.

Examples include:

- The character must be sitting.
- The left wrist must be above the head.
- Both feet must remain in contact with the ground.
- The right arm must be raised.
- The character must face away from the viewer.

Some requirements depend on references outside the skeletal joint positions. These references must be represented explicitly rather than assumed.

Examples include:

| Requirement | Required reference |
|---|---|
| Feet touching the ground | Ground reference or ground line |
| Facing towards or away from the viewer | View direction |
| Hand touching an object | Object position or contact reference |
| Body positioned relative to a surface | Surface reference |

Requirements that depend on unsupported references or unavailable scene information must be identified as unsupported or unresolved. Mosel must not pretend to validate them without the necessary information.

### 3.2 Soft Preferences

Soft preferences describe desired characteristics that Mosel should attempt to satisfy but which may be compromised when they conflict with other requirements or available geometry.

Examples include:

- The arms should be slightly bent.
- The character should lean forward.
- The legs should be positioned close together.
- The head should be tilted slightly to the left.

Soft preferences should have an associated importance or weight, allowing Mosel to compare how closely different construction solutions match the request.

### 3.3 Structured Requirement Representation

Requirements should be represented in a structured format rather than relying exclusively on free-text descriptions throughout construction.

A requirement should be capable of expressing:

- The anatomical subject or joint.
- The requested relationship, position or orientation.
- The relevant reference point or anatomical region.
- Whether the requirement is hard or soft.
- An optional importance or weight for soft preferences.
- Any additional parameters required to interpret the instruction.

For example:

```json
{
  "requirements": [
    {
      "subject": "left_wrist",
      "relation": "above",
      "reference": "head",
      "type": "hard"
    },
    {
      "subject": "right_arm",
      "property": "bend",
      "value": "slightly",
      "type": "soft",
      "weight": 0.6
    },
    {
      "subject": "feet",
      "relation": "contact",
      "reference": "ground",
      "type": "hard"
    },
    {
      "subject": "character",
      "property": "facing_direction",
      "value": "away_from_viewer",
      "type": "hard"
    }
  ]
}
```

This is an illustrative representation, not the final schema.

The exact vocabulary, coordinate references, units and supported relationship types will need to be defined during implementation.

### 3.4 Scene References

Mosel must support references required to interpret spatial requirements.

Initial scene references should include:

- **Ground reference:** Defines the ground line or surface against which contact and height can be evaluated.
- **View direction:** Defines the direction from which the character or pose is being viewed.

These references should be represented separately from the anatomical skeleton.

Additional scene references, such as object positions and contact surfaces, may be introduced as the construction system develops.

The exact representation of these references must remain compatible with the coordinate system established in Document 03.

### 3.5 Requirement Interpretation

The language interpretation component is responsible for translating natural-language instructions into structured requirements.

The construction system should operate on these structured requirements rather than repeatedly interpreting the original text.

This separation allows the interpretation component and construction system to be developed, tested and improved independently.

## 4. Geometric Representation and Adjustments

Pose construction must operate consistently with Mosel's canonical anatomical representation and coordinate system.

### 4.1 Parent-Relative Joint Positions

Pose components should primarily describe joint positions relative to a connected reference landmark rather than relying exclusively on absolute coordinates. The reference applies only to that operation and does not create a permanent parent-child relationship.

For example:

- The elbow position is defined relative to the shoulder.
- The wrist position is defined relative to the elbow.
- The knee position is defined relative to the hip.
- The ankle position is defined relative to the knee.

This allows components to be transferred between different base poses without requiring their original absolute coordinates to match.

A component should define its reference configuration and the relative joint modifications it introduces.

Absolute coordinates may still be used where appropriate, particularly for scene-level references such as ground positions and object locations.

The relationship between parent-relative coordinates, joint orientations and the canonical coordinate system must be formally defined during implementation.

### 4.2 Anatomical Segment Lengths and Foreshortening

Mosel should preserve the underlying anatomical proportions of a pose while allowing its projected appearance to change.

Anatomical segment lengths represent the underlying proportions between connected joints. They should not be unintentionally changed during ordinary pose adjustments.

However, their apparent lengths in a 2D projection may differ.

For example:

- An arm reaching towards the camera may appear shorter.
- A thigh on a seated character facing the viewer may appear shorter due to perspective.
- A limb oriented towards the viewer may have a different projected length from one oriented across the image.

These are legitimate projection effects and must not automatically be treated as anatomical errors.

The construction and validation systems must distinguish between underlying anatomical proportions and projected 2D segment lengths.

The exact method for representing depth, orientation and projection remains open for investigation. The current 2D coordinate system must not be used to enforce fixed projected segment lengths where doing so would reject legitimate foreshortening.

### 4.3 Component Overlap

Multiple components may affect the same anatomical region or joint.

Components must declare which joints and regions they modify, allowing Mosel to identify overlapping modifications before applying them.

When components affect the same joint:

1. Compatible modifications may be combined.
2. Conflicting modifications must be identified.
3. Declared component priorities and explicit user requirements must be considered.
4. Mosel must not silently overwrite one component's modifications with another.

Where a conflict cannot be resolved directly, Mosel should evaluate alternative component combinations or interpretations according to its configured conflict-handling behaviour.

### 4.4 Constraint-Based Adjustments

After component integration, Mosel applies geometric adjustments to satisfy the remaining requirements.

Adjustments may include:

- Joint repositioning.
- Limb orientation changes.
- Anatomical alignment.
- Relative positioning between body parts.
- Geometric modifications to satisfy spatial requirements.

The exact adjustment algorithms remain open for investigation.

However, their implementation must respect the canonical coordinate system, anatomical proportions, component compatibility, scene references and explicit user requirements.

## 5. Adjustment Intensity

Mosel will expose an adjustment intensity setting represented by a continuous value between 0 and 1.

This allows users to control how extensively Mosel modifies a retrieved pose.

| Value | Behaviour |
|---|---|
| 0.0 | Minimise optional modifications and preserve the retrieved pose as much as possible. |
| 0.5 | Allow moderate modifications. |
| 1.0 | Allow extensive modifications and refinement. |

Intermediate values provide finer control rather than forcing users to select predefined adjustment modes.

### 5.1 Relationship with Hard Requirements

Adjustment intensity must not override explicit hard requirements.

For example, if the user requires the left wrist to be above the head, Mosel must attempt to satisfy that requirement even when adjustment intensity is set to 0.1.

If satisfying the requirement requires a substantial modification, Mosel must make that modification or report that the requirement could not be satisfied.

It must not silently leave the requirement unresolved simply because adjustment intensity is low.

### 5.2 Relationship with Soft Preferences

Adjustment intensity primarily controls the extent to which Mosel modifies the pose to satisfy soft preferences and improve the overall result.

A lower value favours preserving the original pose, while a higher value allows more extensive refinement.

The setting must also be accessible through Mosel's API.

## 6. Conflict Resolution

Pose construction may encounter conflicting instructions or incompatible component configurations.

Mosel must distinguish between technical conflicts and unconventional user requests.

An unusual or aesthetically unconventional pose must not automatically be considered incorrect. Mosel should not impose its own assumptions about what a pose should look like.

### 6.1 Technical Conflicts

Technical conflicts occur when two or more requirements cannot be satisfied simultaneously within the supported anatomical representation or construction system.

Examples include:

- Incompatible component configurations.
- Conflicting joint positions.
- Geometric requirements that cannot be represented by the current skeleton.
- Components that cannot be reconciled with their required reference configuration.

Mosel should identify these conflicts rather than silently overwriting instructions or component data.

### 6.2 Conflict Interpretation

Mosel should support configurable conflict interpretation behaviour.

The default behaviour will be **Free Choice**.

Under Free Choice, Mosel evaluates possible interpretations and selects a workable solution when instructions or component configurations conflict.

It should not automatically assume that one instruction is more important than another unless the user's wording establishes that priority.

Alternative interpretation behaviours may be provided in future configurations, allowing users to exercise more direct control over conflict resolution.

### 6.3 Deterministic Behaviour

Deterministic construction should be defined in relation to structured inputs.

Given identical:

- Structured requirements.
- Base pose and component data.
- Scene references.
- Configuration.
- Library pack versions.
- Mosel software version.

Mosel should aim to produce the same construction result.

Natural-language interpretation is a separate process. The same natural-language request may not always produce identical structured requirements if the interpretation model or its settings change.

To support reproducibility, the interpretation model version and relevant sampling settings should be recorded when interpretation history is retained.

When multiple construction solutions are equally suitable, Mosel should use a deterministic tie-breaking procedure.

This should consider declared priorities and stable identifiers rather than relying on arbitrary selection order.

If randomness is introduced as an optional feature in the future, the random seed should be recorded when construction history is enabled.

### 6.4 Automated Integrations

Mosel may be integrated into automated workflows where asking the user for clarification is not possible.

In these situations, its configured conflict interpretation behaviour must determine how construction proceeds.

Mosel should report unresolved conflicts through its output or construction history rather than silently presenting an incomplete result as fully successful.

## 7. Failed Construction

A construction attempt may fail to satisfy all requested requirements.

Mosel must provide configurable behaviour for handling these situations.

Possible behaviours include:

**Return best achievable pose**

- Return the closest workable result.
- Identify requirements that could not be satisfied.
- Preserve information about unresolved constraints.

**Reject incomplete result**

- Do not return an incomplete pose as a successful result.
- Report the construction failure and relevant unresolved requirements.

The selected behaviour must be configurable and accessible through the API.

## 8. Alternative Construction Attempts

Mosel should optionally attempt alternative construction solutions when an initial attempt encounters technical conflicts or fails to satisfy the requested constraints.

This can improve the likelihood of finding a workable result, but repeated attempts may introduce unwanted processing time, particularly on lower-end consumer hardware.

### 8.1 Enable or Disable Alternative Attempts

Alternative construction attempts will be controlled by a configurable setting.

- **Disabled:** Mosel performs the initial construction attempt and follows the configured failure-handling behaviour if necessary.
- **Enabled:** Mosel may explore alternative components, arrangements or interpretations before returning a result.

### 8.2 Maximum Attempts

Users can configure the maximum number of construction attempts.

- Minimum: 1.
- Maximum: 10.

The limit prevents unbounded attempts and gives users control over the trade-off between processing time and construction reliability.

### 8.3 Search Termination

Mosel will provide a configurable option controlling when alternative searching stops.

**Stop at first valid solution**

Mosel stops once it finds a solution satisfying all hard requirements.

This minimises unnecessary computation.

**Continue searching**

Mosel continues evaluating alternative solutions in an attempt to find a closer match to the requested configuration.

### 8.4 Solution Comparison

When comparing alternative solutions, Mosel should use measurable technical criteria rather than subjective aesthetic judgement.

Potential comparison criteria include:

| Criterion | Purpose |
|---|---|
| Constraint satisfaction | Measures how many requested requirements are satisfied. |
| Geometric deviation | Measures the difference between the resulting geometry and requested geometry. |
| Adjustment count | Measures how many modifications were required. |
| Unresolved constraints | Identifies requirements that remain unsatisfied. |

These criteria help compare technically valid solutions.

They must not be used to silently override explicit user instructions or reject unconventional poses simply because they appear unusual.

## 9. Validation

Validation must be integrated into the construction process rather than treated solely as a final processing stage.

Mosel needs to evaluate whether its adjustments are working and whether the resulting pose satisfies the requested constraints.

A basic validation system should therefore be developed alongside the initial adjustment system.

### 9.1 Structural and Technical Validation

Structural validation checks whether the constructed pose is valid within Mosel's supported representation.

This includes:

- Required joints and anatomical relationships are present.
- Coordinate data is valid.
- Joint positions and derived angles are consistent.
- Underlying anatomical segment proportions are preserved where required.
- Projected segment lengths are not incorrectly treated as fixed anatomical lengths.
- Component modifications have been applied consistently.
- Scene references required by constraints are available.
- The resulting pose can be represented by the intended output format.

### 9.2 Anatomical Plausibility

Anatomical plausibility checks identify configurations that violate the supported anatomical model.

For example, a knee bending in a direction that the supported anatomical model does not permit may indicate an invalid configuration.

However, validation must not confuse anatomical impossibility with unusual positioning.

A pose should not be rejected merely because it is unconventional, exaggerated or aesthetically unusual.

The anatomical rules and limits must be defined by the supported anatomical representation rather than subjective assumptions about what a character should look like.

### 9.3 Requirement Validation

The resulting pose must be checked against the structured requirements throughout construction and before being returned.

Validation should identify:

- Satisfied hard requirements.
- Unresolved hard requirements.
- Satisfied soft preferences.
- Unsatisfied soft preferences.
- Requirements that cannot be evaluated because necessary references or capabilities are unavailable.

This information feeds into the configured failure-handling behaviour and alternative construction process.

### 9.4 Incremental Validation

Initial validation should focus on checking whether individual adjustments and component integrations satisfy their intended constraints.

More extensive anatomical plausibility and projection-aware validation can be developed incrementally.

This allows the construction system to be tested from its earliest implementation stages without requiring the complete validation architecture to exist first.

## 10. Construction History and Logging

Mosel should support optional construction history logging.

Construction history can be useful for debugging, understanding how a pose was generated and reproducing construction decisions.

However, retaining every intermediate stage may unnecessarily increase storage requirements and clutter ordinary logs.

Construction history will therefore be controlled through a configurable setting with three options.

| Setting | Behaviour |
|---|---|
| None | Do not retain construction history after processing. |
| Temporary Log | Retain the most recent construction history, replacing it when another pose is generated. |
| Save to Output | Save construction history alongside the generated output. |

### 10.1 Construction History Contents

When enabled, construction history may include:

- Original retrieved pose identifiers.
- Retrieved component identifiers.
- Original user request.
- Interpreted requirements.
- Intermediate pose configurations.
- Geometric adjustments.
- Conflict interpretation decisions.
- Alternative construction attempts.
- Unresolved constraints.
- Validation results.
- Final constructed pose reference.
- Mosel software version.
- Interpretation model version and relevant settings.
- Configuration used during construction.
- Random seed, if applicable.

Construction history should remain separate from ordinary operational logs.

Disabling construction history must not disable essential error reporting or diagnostic information required for Mosel to operate.

The visibility of construction history should also be configurable. It should remain hidden during ordinary use unless enabled through settings or explicitly requested by the user.

## 11. Pose Provenance and Reproducibility

Constructed poses should retain references to the library data used to create them.

This provides traceability without requiring Mosel to preserve every intermediate construction stage.

### 11.1 Source References

A constructed pose should retain references to:

- Its original retrieved base pose.
- Any reusable components incorporated during construction.
- The originating pack identifier.
- The relevant pack version.

Pack identifiers and versions are important because community packs may change over time. A reference to a pack and version helps identify the exact source data used during construction.

An example of constructed pose metadata:

```json
{
  "id": "mosel_generated:pose_001",
  "derived_from": [
    {
      "id": "mosel_core:sit_001",
      "pack": "mosel_core",
      "version": "1.0.0"
    },
    {
      "id": "mosel_components:crossed_legs_001",
      "pack": "mosel_components",
      "version": "1.0.0"
    }
  ]
}
```

This is an illustrative representation, not the final schema.

### 11.2 Preserve Original Data

Original library poses and components must never be overwritten by construction.

Mosel should operate on working copies and produce a separate constructed result.

This ensures that original community content remains unchanged and reusable.

### 11.3 Provenance and Reproducibility

Source references establish where a constructed pose originated, but they are not sufficient by themselves to guarantee reproducibility.

Reproducing a construction also requires relevant information about the process that generated it.

Where reproducibility information is retained, it should include:

- Original user request.
- Interpreted structured requirements.
- Base pose and component references, including pack versions.
- Scene references.
- Configuration used during construction.
- Mosel software version.
- Interpretation model version and relevant settings, if applicable.
- Random seed, if applicable.

The amount of information retained will depend on the selected construction history setting.

A constructed pose's provenance should remain separate from its construction history. Provenance identifies source data, while construction history records the process and decisions involved in producing the result.

## 12. Saving Constructed Poses

Constructed poses should not automatically be added to the user's pose library.

Generated poses are considered temporary outputs unless the user explicitly chooses to keep them.

When a user chooses to save a constructed pose:

1. Mosel assigns it a unique identifier.
2. The constructed pose is saved as a separate library entry.
3. Its source references are retained.
4. The original library poses and components remain unchanged.

This prevents the pose library from becoming cluttered with temporary or disposable construction results.

It also allows users to build their own collections of useful constructed poses over time.

## 13. Configuration System

Pose Construction settings must be configurable rather than relying on fixed internal behaviours.

Mosel will include a configuration loader and saver, allowing users to load, modify and save configuration files.

### 13.1 Configuration Format

Configuration files will use JSON.

JSON provides:

- Human-readable configuration files.
- Compatibility with external applications.
- Straightforward loading and saving.
- Easy modification using ordinary text editors.
- A consistent format for API integrations.

Configuration versioning should be supported so that Mosel can recognise older configurations and migrate them when the settings structure changes.

### 13.2 Default Configurations

Mosel will ship with three default configurations.

| Configuration | Intended behaviour |
|---|---|
| Low Resource | Prioritises reduced processing demands and minimal construction attempts. |
| Balanced | Balances processing time and construction quality. |
| Thorough | Allows more extensive construction attempts and refinement. |

These configurations are starting points rather than restrictions.

Users can modify individual settings and save their own configuration files.

### 13.3 API Compatibility

Configuration settings should be accessible through Mosel's API.

External applications should be able to supply configurations and control supported construction behaviours without requiring users to modify Mosel's internal implementation.

## 14. Initial Implementation Priorities

Pose Construction should be implemented incrementally.

Suggested priorities:

1. Define the structured requirement representation and supported references.
2. Define parent-relative component coordinates and geometric adjustment rules.
3. Implement base pose retrieval and working-copy creation.
4. Implement anatomical component integration.
5. Implement basic requirement validation alongside geometric adjustments.
6. Implement constraint-based geometric adjustments.
7. Implement adjustment intensity.
8. Implement technical conflict detection and deterministic Free Choice interpretation.
9. Implement configurable failure handling.
10. Implement optional alternative construction attempts and attempt limits.
11. Expand validation to include anatomical plausibility and projection-aware checks.
12. Implement measurable solution comparison and configurable search termination.
13. Implement construction history logging.
14. Implement pose provenance and source references.
15. Implement explicit saving of constructed poses.
16. Implement JSON configuration loading and saving.
17. Investigate and evaluate direct keypoint generation against retrieval-based construction.

The implementation should prioritise reliable construction and predictable behaviour before introducing more extensive optimisation.

## 15. Design Status

This document establishes the intended behaviour and design principles for Mosel's Pose Construction system.

Some implementation details remain open, including:

- Exact geometric adjustment algorithms.
- Constraint evaluation methods.
- Solution comparison weights.
- Final structured requirement schema.
- Exact component modification representation.
- Parent-relative coordinate conventions and orientation handling.
- Projection and foreshortening representation.
- Anatomical plausibility rules and limits.
- Scene reference representation.
- Configuration schema and default configuration values.
- Direct keypoint generation architecture and performance.

These should be defined during implementation and validation rather than prematurely fixed in the architecture documentation.
