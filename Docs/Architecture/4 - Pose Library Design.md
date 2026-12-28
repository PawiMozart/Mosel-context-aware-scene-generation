# 04 — Pose Library Design

## 1. Purpose

The Mosel Pose Library provides a structured collection of reusable poses and pose components that Mosel can retrieve, combine and modify to satisfy natural-language requests.

Rather than generating every pose from scratch, Mosel prioritises retrieving existing poses and components. This reduces computational requirements, improves consistency and provides a foundation for procedural pose construction.

The library is designed to support both the core Mosel installation and independently developed community pose packs.

## 2. Library Structure

The library contains two primary types of entries:

### 2.1 Complete Poses

Complete poses represent an entire body configuration.

Examples include:
- Standing
- Sitting
- Kneeling
- Crouching
- Lying down
- Walking

Each complete pose contains its own anatomical coordinate data and descriptive metadata.

### 2.2 Reusable Pose Components

Pose components represent individual anatomical configurations or partial body arrangements that can be reused across multiple poses.

Examples include:
- Crossed legs
- Raised arms
- Bent elbows
- Tilted torso
- Turned head
- Extended leg

Components can be retrieved independently and used during pose construction or modification.

The architecture supports both complete poses and reusable components from the beginning, even if the initial implementation primarily relies on complete poses.

## 3. Canonical Anatomical Representation

All native Mosel poses and components must use a shared canonical anatomical representation.

This is necessary to ensure that components from different contributors can be retrieved and combined without requiring individual skeleton definitions to be reconciled every time.

### 3.1 Canonical Skeleton

Mosel will maintain one standardised skeleton graph and set of anatomical landmarks.

The canonical representation defines:
- Standardised joint and landmark identifiers.
- Anatomical landmarks and the connections between them.
- Consistent anatomical left and right, from the character's perspective.
- A defined neutral or rest pose.
- Coordinate conventions and reference spaces.
- Consistent units and axis conventions.

The exact skeleton definition and coordinate conventions are maintained in the Anatomical Representation and Coordinate System documents.

All native library entries must conform to these definitions.

### 3.2 External Skeleton Compatibility

Contributors may create poses using external tools or formats.

However, external skeletons and coordinate systems must be converted into Mosel's canonical representation before their data can be used natively.

Conversion should be handled through dedicated adapters.

This ensures that contributors retain flexibility in their creation tools without compromising compatibility between library entries.

### 3.3 Coordinate Independence

Pose data must remain independent of output image resolution and canvas dimensions.

The library stores anatomical configurations using Mosel's internal coordinate conventions. Output adapters and framing transformations handle the conversion required by downstream systems.

Refer to Document 03 — Coordinate System for the detailed coordinate specification.

## 4. Pose Metadata

Every library entry must contain structured metadata alongside its coordinate information.

The metadata provides Mosel with information about what a pose represents without requiring it to load every pose's coordinate data during retrieval.

A standard pose entry should include:

| Field | Purpose |
|---|---|
| Unique ID | Identifies the pose or component within its pack namespace. |
| Name | Human-readable name. |
| Description | Natural-language explanation of the pose. |
| Category | General classification. |
| Anatomical attributes | Structured description of the pose's configuration. |
| Tags | Searchable descriptive terms. |
| Aliases | Alternative names or phrases. |
| Coordinates | Canonical anatomical coordinate data. |
| Derived from | Optional reference to an original pose or component. |

Additional metadata may be introduced as the architecture develops.

### 4.1 Standardised Attributes

Standardised anatomical attributes provide a consistent description of pose geometry.

These attributes allow Mosel to compare poses based on their actual configurations rather than relying exclusively on their names.

Examples include:
- Torso inclination.
- Elbow bend.
- Knee bend.
- Arm extension.
- Leg separation.
- Head orientation.

Geometric attributes should be derived from canonical pose coordinates wherever possible.

Where derived attributes are stored for faster retrieval, they must be validated against the underlying coordinate data.

### 4.2 Controlled Geometric Vocabulary

Geometric attributes must use a controlled vocabulary and defined measurement conventions.

For example, an elbow bend should not rely on an undefined description such as "slightly bent". It should be represented using a measurable angle or a defined range.

The attribute schema should specify:
- Accepted attribute names.
- Valid values and measurement units.
- Defined angle conventions.
- Applicable anatomical landmarks.
- Permitted ranges or categories.

This allows Mosel to compare attributes consistently across independently created pose packs.

### 4.3 Semantic Descriptions

Not every description can or should be reduced to geometry.

Terms such as:
- Relaxed.
- Defensive.
- Casual.
- Dramatic.
- Confident.

May describe the intended appearance or interpretation of a pose rather than a precise anatomical configuration.

These should be treated as semantic descriptions rather than authoritative geometric attributes.

Semantic descriptions help the language interpretation model understand natural-language requests, while the canonical coordinates and geometric attributes provide the actual anatomical information.

### 4.4 Custom Tags and Descriptions

Contributors may introduce their own tags, terminology and alternative descriptions.

For example, a contributor might create a pose with the custom tag `dragon_perch`.

The pose could also include the description:

"A low crouching position with both feet planted, knees bent and torso leaning forward."

This gives Mosel two ways to identify the pose:

1. Recognise the custom terminology through its language interpretation model.
2. Match the natural-language description and anatomical attributes against the user's request.

Custom tags do not replace standardised anatomical attributes.

Contributors are responsible for ensuring their custom terminology is understood correctly. They may train their own Mosel language interpretation model, adjust their library descriptions or remove ambiguous terminology.

Contributions using existing standardised attributes should not require changes or retraining to Mosel's core language interpretation model.

### 4.5 Terminology Conflicts

Different contributors may introduce overlapping phrases or conflicting definitions.

For example, two contributors might use `dragon_perch` to describe different poses.

Multiple phrases referring to the same pose are acceptable. The concern is when the same phrase refers to different poses without sufficient context to distinguish them.

Mosel should be capable of identifying potential conflicts during library validation and providing users with a way to resolve them.

Users should be able to configure pack priority or terminology precedence when multiple installed packs define overlapping terms.

Possible resolutions include:
- Training the language model to recognise the contributor's intended terminology.
- Adjusting pose descriptions and attributes.
- Renaming or removing ambiguous phrases.
- Using unique namespaces for custom terminology.
- Changing the priority of an installed pack.

The original pack definitions should remain unchanged when users configure their own priorities.

## 5. Pose Identification and Retrieval

Every pose and component must have a globally unique identifier.

Identifiers must include their owning library or pack namespace.

For example:

- `mosel_core:sit_001`
- `dragon_poses:sit_001`
- `fantasy_pack:sit_001`

This prevents identifier collisions when multiple libraries are installed.

Human-readable names and tags remain separate from unique identifiers.

### 5.1 Retrieval Process

When a user submits a natural-language request, Mosel's language interpretation component converts the request into structured requirements.

The retrieval system then:

1. Receives the structured requirements.
2. Identifies mandatory conditions and optional preferences.
3. Searches the indexed pose metadata.
4. Filters candidates using relevant anatomical attributes and categories.
5. Ranks candidates according to how closely they match the request.
6. Checks whether the best candidate meets the required confidence threshold.
7. Selects a suitable pose or component.
8. Passes the retrieved coordinate information to the pose construction system.

This approach avoids requiring the language model to memorise the entire pose library or inspect every pose individually.

### 5.2 Hard Requirements and Preferences

Retrieval must distinguish between requirements that must be satisfied and characteristics that are merely preferred.

**Hard requirements** are conditions that a candidate must satisfy.

Examples:
- The character must be sitting.
- The character must be lying down.
- The character must have both feet planted.

**Preferences** are characteristics that improve a candidate's suitability but are not mandatory.

Examples:
- Crossed legs.
- Raised arms.
- Forward-leaning torso.
- Turned head.

Negation must also be represented explicitly.

For example, a request for a seated character with arms not crossed must exclude candidates that violate that condition.

A candidate that fails a hard requirement must not be selected simply because it scores highly against other preferences.

### 5.3 Weighted Matching

Pose retrieval should use weighted matching to rank candidate entries.

Different preferences can carry different levels of importance.

For example, a request for a seated character with crossed legs should prioritise the seated configuration and crossed-leg arrangement over less important descriptive similarities.

The retrieval system should favour the candidate with the strongest overall match.

An initial implementation should use deterministic ranking and select the highest-scoring candidate that satisfies the hard requirements.

More advanced probabilistic selection and embedding-based retrieval can be explored later.

The weighting system should remain configurable as evaluation reveals which attributes contribute most to successful retrieval.

### 5.4 Retrieval Confidence and Failure Handling

Mosel must not automatically select the highest-scoring candidate when no candidate is sufficiently suitable.

A minimum confidence threshold should determine whether a retrieved pose is acceptable.

If no candidate satisfies the hard requirements or reaches the required threshold, Mosel should be able to:

- Report that no suitable pose was found.
- Attempt to construct a pose using compatible components.
- Ask for clarification when the request is ambiguous.

The system should distinguish between a successful retrieval and a fallback to procedural construction.

This prevents Mosel from presenting an unsuitable pose as a successful match.

## 6. Pose Component Compatibility and Construction

Reusable components must be designed with explicit compatibility information.

Simply retrieving two components does not guarantee that they can be combined into a coherent pose.

### 6.1 Component Metadata

Each component should define:

| Field | Purpose |
|---|---|
| Controlled joints | Identifies which joints or anatomical regions the component modifies. |
| Coordinate data | Stores the component's anatomical configuration. |
| Reference configuration | Defines the pose or anatomical state the component expects. |
| Compatibility constraints | Defines which configurations the component can be used with. |
| Contact points | Optional anatomical or environmental interaction references. |
| Priority | Helps resolve conflicts when multiple components affect the same region. |

### 6.2 Relative and Absolute Configurations

Components must explicitly define how their coordinate information is interpreted.

A component may represent:
- An absolute anatomical configuration.
- A relative modification to an existing configuration.

Relative modifications allow components to be reused across different complete poses without requiring every component to contain an entirely independent skeleton.

The component schema must identify its reference configuration and how its values are applied.

### 6.3 Compatibility Constraints

Some components are only appropriate for particular pose configurations.

For example, crossed legs may have different anatomical configurations depending on whether the character is sitting or lying down.

A component should therefore be able to specify compatible base configurations or required anatomical conditions.

Compatibility information prevents Mosel from combining components that are individually valid but unsuitable together.

### 6.4 Component Conflicts

Two components may attempt to modify the same anatomical region.

For example, one component may require the torso to remain upright while another requires it to lean significantly forward.

Mosel must identify these conflicts before applying the components.

Conflict resolution should consider:
- Which joints are affected.
- Whether the modifications are relative or absolute.
- Component compatibility.
- Declared priorities.
- Whether the requested configuration can be reconciled.

The system should not silently overwrite conflicting anatomical information.

Where conflicts cannot be resolved reliably, Mosel should reject the combination or attempt an alternative construction.

### 6.5 Contact Points

Components may optionally define contact points to describe important anatomical relationships.

Examples include:
- A hand resting on a knee.
- A foot contacting the ground.
- A hand supporting the torso.
- Two limbs crossing or touching.

Contact information can help Mosel preserve meaningful relationships when combining or modifying components.

## 7. Library Organisation and Storage

The library should use a structured, machine-readable format.

JSON is the proposed initial storage format because it supports structured metadata, coordinate information and compatibility with conventional software tooling.

The library should be organised into logical directories to make it understandable and manageable for contributors.

An example structure:

```text
pose_library/
├── templates/
│   ├── standing/
│   ├── sitting/
│   └── lying/
│
├── components/
│   ├── arms/
│   ├── legs/
│   ├── torso/
│   └── head/
│
└── schemas/
    ├── pose.schema.json
    └── component.schema.json
```

The directory structure is intended for organisation and human navigation. Mosel's retrieval system should use metadata and indexing rather than depending on directory names to understand pose meaning.


### 7.1 Complete Pose Entry Format

A complete pose entry stores the metadata, skeleton reference, anatomical landmark positions, and orientation information required to reconstruct a canonical Mosel pose.

Every complete pose must contain all 17 primary landmarks defined by the referenced skeleton version.

Each landmark must record:
- Its unique landmark identifier.
- Its position, or `null` when unavailable.
- Its position state (`KNOWN` or `UNAVAILABLE`).
- Its visibility state (`SHOWN` or `HIDDEN`).

Landmark positions must follow Document 03 — Coordinate System. The tailbone must have a known position at `(0, 0)` in every valid complete pose.

The JSON representation is the persistent storage format. When loaded, coordinate values are converted into Mosel's runtime representation using NumPy `float32` arrays.

#### 7.1.1 Complete Pose Example

The following example demonstrates a complete pose entry using the Mosel Human v1.0 skeleton.

```json

{
  "schema_version": "1.0",
  "metadata": {
    "id": "mosel_core:human_standing_001",
    "name": "Standing Neutral",
    "description": "The default human skeleton configuration, used as the baseline pose.",
    "category": "standing",
    "anatomical_attributes": {},
    "tags": [
      "standing",
      "neutral",
      "baseline"
    ],
    "aliases": [
      "idle",
      "default standing"
    ],
    "derived_from": null
  },
  "skeleton": {
    "id": "human",
    "version": "1.0"
  },
  "landmarks": [
    {
      "landmark": "head",
      "position": { "x": 0.0, "y": 0.7, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "neck",
      "position": { "x": 0.0, "y": 0.6, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "sternum",
      "position": { "x": 0.0, "y": 0.3, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "spine",
      "position": { "x": 0.0, "y": 0.0, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "tailbone",
      "position": { "x": 0.0, "y": -0.3, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "left_shoulder",
      "position": { "x": 0.3, "y": 0.45, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "right_shoulder",
      "position": { "x": -0.3, "y": 0.45, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "left_elbow",
      "position": { "x": 0.5, "y": -0.4, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "right_elbow",
      "position": { "x": -0.5, "y": -0.4, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "left_wrist",
      "position": { "x": 0.8, "y": -0.1, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "right_wrist",
      "position": { "x": -0.8, "y": -0.1, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "left_hip",
      "position": { "x": 0.2, "y": -0.2, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "right_hip",
      "position": { "x": -0.2, "y": -0.2, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "left_knee",
      "position": { "x": 0.4, "y": -0.6, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "right_knee",
      "position": { "x": -0.4, "y": -0.6, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "left_ankle",
      "position": { "x": 0.3, "y": -0.8, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    },
    {
      "landmark": "right_ankle",
      "position": { "x": -0.3, "y": -0.8, "z": 0.0 },
      "position_state": "KNOWN",
      "visibility_state": "SHOWN"
    }
  ],
  "orientation": {
    "facing_direction": "FRONT",
    "head_orientation": "FRONT",
    "head_pitch": 0.0
  }
}

```

The example coordinates illustrate the storage structure. They are not intended to establish a new standing-pose standard.

### 7.2 Schema Requirements

The complete-pose schema must define:
- All 17 primary landmarks.
- Landmark position and visibility states.
- Skeleton compatibility requirements.
- Required metadata fields.
- Orientation fields and their accepted values.
- Canonical coordinate conventions.

A valid example entry must be maintained alongside the schema.


## 8. Community Pose Packs

Mosel should support independently developed pose packs to encourage community contributions and allow users to expand their libraries without modifying the core installation.

Community packs should be independently distributed and installed.

Mosel will not maintain an officially recommended or endorsed collection of third-party packs.

### 8.1 Pack Structure

Each pose pack should contain a manifest, pose data and any required dependencies.

Example:

```text
pose_packs/
└── dragon_poses/
    ├── manifest.json
    │
    ├── dependencies/
    │   ├── shared_anatomy/
    │   └── fantasy_components/
    │
    └── poses/
        ├── dragon_perch.json
        └── dragon_stretch.json
```

### 8.2 Pack Manifest

Each pack must include a manifest describing its identity and requirements.

The manifest should contain:

| Field | Purpose |
|---|---|
| ID | Globally unique pack identifier. |
| Name | Human-readable pack name. |
| Description | Brief explanation of the pack's contents. |
| Author | Contributor or creator. |
| Version | Current pack version. |
| License | Pack distribution and usage terms. |
| Schema version | Required Mosel data schema version. |
| Dependencies | Required dependencies and version requirements. |

The manifest should also identify licensing and attribution requirements for bundled dependencies.

Additional manifest fields may be introduced when needed.

### 8.3 Dependencies

Pose packs should support dependencies to allow contributors to reuse existing poses, components and shared anatomical resources.

Each pack should have a dedicated `dependencies/` directory for bundled dependency files.

The manifest should identify each dependency and specify its required version.

Bundled dependencies should remain isolated within their owning pack.

For example, two packs may contain different versions of `shared_anatomy` without one automatically replacing the other's version.

This avoids unexpected compatibility problems between independently developed packs.

Mosel should validate that:
- Declared dependencies are present.
- Required versions are satisfied.
- Dependency identifiers are valid.
- Dependency schemas are compatible.
- Licensing and attribution information is retained.

Automatic downloading or installation of dependencies is not required for the initial implementation.

### 8.4 Dependency Licensing

Bundling third-party content must not remove or override its original licensing requirements.

Dependency metadata should retain:
- Original author or source.
- License identifier or license information.
- Required attribution.
- Any applicable usage restrictions.

Pack authors remain responsible for ensuring they have permission to redistribute bundled content.

## 9. Community Contributions and Compatibility

Community contributions should follow the standard Mosel data schema.

Contributors may introduce:
- New complete poses.
- Reusable pose components.
- Custom tags and terminology.
- Alternative descriptions and aliases.
- Additional anatomical configurations supported by their chosen creation tools.

All contributions must be converted into the canonical Mosel anatomical representation before they can be used natively.

Contributions using existing standardised attributes should not require changes or retraining to Mosel's core language interpretation model.

Custom terminology may require contributors to train or configure their own language interpretation model.

Mosel should support indexing and validating installed community packs so their contents can be incorporated into the retrieval system.

The core library and community libraries should remain logically separate.

### 9.1 Pack Priority

Users should be able to configure the priority of installed packs.

This allows them to resolve overlapping terminology and determine which contribution takes precedence when multiple packs provide competing interpretations.

Pack priority should affect retrieval and terminology resolution without modifying the original pack contents.

## 10. Validation and Security

Community pose packs are third-party contributions and should be treated as untrusted data.

Mosel should provide technical validation to check:

- Correct file structure.
- Valid metadata and coordinate formats.
- Canonical skeleton compatibility.
- Unique, namespaced identifiers.
- Required manifest fields.
- Dependency availability and compatibility.
- Schema compatibility.
- Geometric attribute consistency.
- Component compatibility declarations.
- Potentially conflicting terminology.

Passing validation confirms technical compatibility only. It does not certify the quality, safety, authenticity or trustworthiness of a community pack.

Third-party pose packs should be data-only. Installing or loading a pack must not grant it permission to execute arbitrary code.

Mosel will not officially endorse, approve or moderate third-party pose packs.

Users remain responsible for choosing which community contributions they install.

## 11. Extensibility

The Pose Library should be designed to accommodate future improvements without requiring a fundamental redesign.

Potential extensions include:

- More advanced semantic retrieval.
- Embedding-based similarity search.
- Improved attribute weighting.
- More sophisticated component combinations.
- Expanded anatomical schemas.
- Improved component compatibility handling.
- Additional community pack capabilities.
- More advanced dependency management.
- Improved language interpretation and custom terminology support.

These extensions should build upon the existing canonical representation, metadata, identification and retrieval architecture.

## 12. Initial Implementation Priorities

The initial implementation should prioritise:

1. A standardised JSON schema for complete poses and components.
2. A canonical anatomical representation.
3. Unique, namespaced identifiers.
4. Structured metadata and natural-language descriptions.
5. Controlled geometric attributes.
6. Basic weighted retrieval with hard requirements and preferences.
7. A minimum retrieval confidence threshold and failure handling.
8. Component compatibility and conflict detection.
9. Local library indexing.
10. Community pack manifests and validation.
11. User-configurable pack priority.
12. Bundled, isolated dependency support.
13. Dependency licensing and attribution.

More advanced retrieval, model training workflows and dependency management can be developed incrementally.

## 13. Design Status

The Pose Library provides Mosel with a structured, extensible and community-driven source of reusable anatomical configurations.

Its architecture is based on a shared canonical skeleton, consistent anatomical data, controlled metadata, compatible pose components and an extensible retrieval system.

Community contributions are encouraged, while responsibility for pack content, licensing and distribution remains with their respective creators.

The initial implementation should focus on reliable pose retrieval, consistent anatomical representation and safe integration of independently developed libraries.
