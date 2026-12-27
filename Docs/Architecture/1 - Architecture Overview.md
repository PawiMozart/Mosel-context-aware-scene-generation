# 01 — Architecture Overview

## 1. Purpose

Mosel (Model and Muse) is a modular system for translating natural-language scene descriptions into structured pose data for image generation.

Its primary objective is to improve pose control on consumer hardware by separating pose interpretation and construction from image generation.

Mosel is the overall architecture, not a single model. It combines language interpretation, pose retrieval, anatomical representation, validation and output conversion through independently replaceable modules.

## 2. Design principles

- **Consumer hardware:** Prioritise computational efficiency and avoid unnecessary model inference.
- **Library-first construction:** Retrieve existing pose data before attempting more expensive construction methods.
- **Modularity:** Allow models, skeleton definitions, pose libraries and output adapters to be replaced independently where compatible.
- **Separation of responsibilities:** Language interpretation, geometric processing and image generation remain distinct.
- **User intent:** Anatomical constraints guide validation and adjustment without automatically overriding an explicitly requested pose.
- **Transparency:** Report unsupported information, validation warnings and conversion losses rather than silently discarding them.

## 3. System architecture

Mosel is hosted within ComfyUI. Its internal modules process a prompt and produce structured pose data that can be converted into a format supported by the downstream image-generation workflow.

### 3.1. Processing workflow

**Inputs:**

- Natural-language prompt.
- Optional character card containing explicitly supplied measurements and proportions.
- Requested canvas dimensions and framing.
- Processing configuration.

**Processing stages:**

1. **Prompt input** — Receive a natural-language prompt through ComfyUI or an external integration such as SillyTavern.
2. **Intent interpretation** — A lightweight language model extracts pose requirements and, where provided, character measurements from the character card.
3. **Pose retrieval** — Mosel searches the pose library for the most suitable complete pose.
4. **Pose construction and adjustment** — Where supported, Mosel Core modifies the retrieved pose using geometric rules.
5. **Validation** — Mosel evaluates the resulting pose against the requested requirements and applicable anatomical and character constraints.
6. **Framing** — Mosel positions and scales the validated pose for the requested canvas dimensions and framing.
7. **Output conversion** — The selected adapter converts Mosel's canonical pose data into the required external format.
8. **Image generation** — The downstream image-generation workflow consumes the converted pose data.

These stages describe the broader architecture. The initial implementation introduces them incrementally, beginning with complete-pose retrieval and including OpenPose output conversion in the initial release.

### 3.2. Core system data

Mosel operates on several distinct forms of data:

- **Skeleton definitions:** Versioned anatomical graphs defining available landmarks and their connections.
- **Pose libraries:** Collections of complete poses represented using compatible skeleton definitions.
- **Character constraints:** Character-specific measurements, proportions and angular constraints supplied separately from the underlying skeleton.
- **Pose data:** The current arrangement of landmarks and associated pose metadata, including facing direction.
- **Processing configuration:** Settings governing retrieval, adjustment, validation, framing and output.

Skeleton definitions describe anatomical structure, while character constraints describe the proportions of a particular character.

Neither should be embedded permanently into individual poses. A pose library or pack may provide its own compatible skeleton definitions and associated resources.

### 3.3. Output adapters

Mosel Core produces canonical pose data independently of any particular image-generation format.

Output adapters translate that data into formats required by downstream systems.

The default OpenPose adapter ships with Mosel as part of the initial release but remains a separate module from Mosel Core. Mosel and its adapters can therefore be loaded independently within ComfyUI.

Additional adapters may be developed without requiring changes to the core pose-processing system.

Adapters must disclose information they cannot represent. The handling of warnings for unsupported information may be configurable.

A conversion failure must be logged and must stop the conversion process. A failed conversion must not be presented as successful output.

## 4. Anatomical representation

### 4.1. Skeleton definitions

Mosel represents anatomy through versioned skeleton definitions.

A skeleton defines the available anatomical landmarks and the connections between them. The exact landmark set, naming conventions and attachment rules are defined in Document 02 — Anatomical Representation.

Skeleton definitions are separate from individual poses, allowing multiple poses and character constraint sets to use the same anatomical structure.

### 4.2. Body parts and detail sets

Mosel distinguishes the primary body representation from additional anatomical detail.

The primary representation establishes the major anatomical landmarks and their connections. Detail sets extend this representation with more specific anatomical structures, such as the face, hands and feet.

For example, the ankle is a primary landmark, while the foot is a detailed body part attached at the ankle.

Detail sets describe anatomical structure. They are not reusable pose components.

The detailed landmark layouts and attachment conventions are defined in Document 02.

### 4.3. Connection graph

The skeleton is represented as a connection graph rather than a strict anatomical hierarchy.

A landmark may connect to multiple other landmarks. For example, the sternum may connect to both shoulders, while each shoulder also maintains a connection to the neck.

These connections do not establish permanent parent-child transformation relationships.

The distinction between primary anatomy and detailed anatomy is a hierarchy of representation detail, not a hierarchy of joint transformations.

Document 02 defines the skeleton's connection and attachment conventions. Document 05 defines how those connections are used during pose adjustment.

## 5. Pose representation

A pose is a complete arrangement of a skeleton's landmarks, together with relevant metadata.

Pose data may include facing direction, landmark availability and other information required to interpret the arrangement correctly.

A **pose component** is a reusable partial pose, such as crossed legs or raised arms, that may eventually be combined with other pose data.

Pose components are distinct from anatomical detail sets. Their retrieval and composition are future capabilities and are not required for the initial complete-pose retrieval implementation.

Canonical coordinates, facing direction and framing conventions are defined in Document 03 — Coordinate System.

## 6. Language interpretation

The language model interprets the user's description and translates it into structured requirements that Mosel can process.

Its responsibilities include:

- Identifying the requested pose and relevant descriptive phrases.
- Extracting explicit pose requirements.
- Extracting explicitly supplied character measurements from the character card where applicable.
- Identifying requirements that cannot be matched or represented.

The language model does not directly control final landmark coordinates in the primary architecture.

Mosel Core remains responsible for geometric processing, allowing the language model to be replaced without redesigning the anatomical system.

## 7. Pose retrieval and construction

Retrieval is the primary approach for the initial implementation.

Mosel first attempts to match the interpreted prompt to a complete pose in its library. This allows the retrieval system to be evaluated independently before introducing geometric adjustment or partial-pose composition.

Later implementations may adjust retrieved poses using deterministic geometric rules, character constraints and anatomical connections.

Direct keypoint generation will be evaluated against the retrieval-based approach as an experimental alternative rather than assumed to be superior.

Pose component retrieval, composition and procedural construction remain future extensions.

The detailed construction methods and their priority are defined in Document 05 — Pose Construction.

## 8. Validation and framing

Mosel validates pose data against the interpreted requirements and applicable anatomical and character constraints.

Validation distinguishes invalid data from a pose that is structurally valid but violates an expected anatomical proportion or angle.

In 2D, a projected limb appearing shorter than its expected anatomical length is not automatically a proportion violation. Foreshortening must be considered when interpreting projected measurements.

An explicitly requested pose may exceed anatomical expectations. In such cases, Mosel should report the violation without automatically replacing the user's intended pose.

Following validation, framing positions and scales the pose for the requested canvas.

Framing includes 2D positioning, uniform scaling and intentional clipping. It is not the future camera system and does not imply 3D perspective simulation.

Canonical coordinate and framing conventions are defined in Document 03. Conversion into external pixel coordinates belongs to the output adapter.

## 9. Modularity and extensibility

Mosel is designed so that individual modules can evolve without requiring a complete system redesign.

Potential extensions include:

- Additional pose libraries and community-created packs.
- Alternative language models.
- Additional skeleton definitions.
- New anatomical detail sets.
- Pose component retrieval and composition.
- Additional output adapters.
- Future 3D representation and camera functionality.

Compatibility must be explicit. A module should not silently assume that another module supports information it cannot represent.

## 10. Initial implementation scope

The first implementation milestone focuses on natural-language retrieval of complete poses.

Its primary objectives are to:

- Interpret a single-subject prompt.
- Retrieve the best matching complete pose from a compatible library.
- Report retrieval relevance and unmatched requirements.
- Evaluate retrieval performance independently of later adjustment capabilities.

The initial release also includes the default OpenPose adapter, allowing retrieved poses to be converted into a usable format for downstream image generation.

The adapter remains separate from Mosel Core and does not require retrieval and conversion to be evaluated as a single operation.

Geometric adjustment, advanced character-specific constraints, expanded anatomical detail and other construction capabilities will be introduced and evaluated incrementally.

## 11. Architecture document references

- **02 — Anatomical Representation:** Skeleton definitions, landmarks, connections, detail sets and attachment conventions.
- **03 — Coordinate System:** Canonical coordinates, facing direction, framing and coordinate-space boundaries.
- **04 — Pose Library Design:** Pose storage, metadata and library organisation.
- **05 — Pose Construction:** Retrieval, adjustment and future construction methods.
- **06 — Output Compatibility:** Adapter responsibilities, conversion and compatibility.
- **07 — Validation and Testing:** Validation rules, evaluation methods and testing criteria.
- **08 — Software Architecture:** Module interfaces, data flow, implementation boundaries and ComfyUI integration.
