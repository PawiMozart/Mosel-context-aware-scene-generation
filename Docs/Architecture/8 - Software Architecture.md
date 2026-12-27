# Document 08 — Software Architecture

## 1. Purpose and Scope

This document defines Mosel's software architecture, component responsibilities, internal data exchange, processing structure and extensibility.

Mosel is designed as a modular system hosted within ComfyUI. Its architecture separates natural-language interpretation, pose retrieval, anatomical processing, validation and output conversion.

The initial implementation focuses on retrieving complete skeletal poses and producing OpenPose-compatible output. The architecture should allow future expansion into pose adjustment, additional skeleton definitions, alternative output formats and persistent 3D scene manipulation.

## 2. System Architecture

Mosel consists of the following primary components:

1. Language Model (LLM)
2. Mosel Core
3. Pose Library
4. Skeleton Definitions
5. Character Constraints
6. Output Adapters
7. ComfyUI Integration

These components communicate through defined internal data structures and interfaces.

### 2.1 Language Model

The LLM interprets natural-language instructions and converts them into structured requirements for Mosel Core.

Responsibilities include:

- Interpreting user prompts.
- Identifying intended poses and movements.
- Extracting requested adjustments.
- Resolving linguistic ambiguity where possible.
- Extracting character information and explicitly supplied anatomical measurements or constraints from character cards.
- Identifying relevant skeleton and character information.
- Converting extracted information into structured data for Mosel Core.

The LLM determines what the user intends, not how the anatomical calculations should be performed.

It must not directly modify Mosel's canonical anatomical representation or independently generate final skeletal coordinates.

The LLM must not invent missing character measurements or constraints.

The LLM should remain replaceable, allowing different models and inference runtimes to be used.

### 2.2 Mosel Core

Mosel Core manages the internal processing and anatomical operations.

Responsibilities include:

- Managing and querying the pose library.
- Retrieving the best-matching complete pose.
- Calculating and reporting retrieval relevance.
- Applying requested pose adjustments.
- Performing geometric calculations.
- Enforcing anatomical constraints where applicable.
- Handling compensatory movement.
- Validating skeletal data and pose integrity.
- Reporting unresolved requirements, conflicts and processing limitations.

Mosel Core determines how requested operations are implemented.

It should use the least computationally demanding suitable method. Geometric calculations and predefined anatomical rules should be preferred when sufficient. Replaceable learned models may be introduced where more complex behaviour requires them.

If an operation cannot be performed reliably, Mosel Core must report the limitation rather than silently produce misleading results.

#### 2.2.1 Anatomical Constraints

Mosel supports character-specific constraints associated with a selected skeleton definition.

Constraints include:

- Expected distances between connected joints.
- Expected angles between pairs of connections meeting at a joint.

The skeleton definition establishes the available joints and their connections. Character constraints provide the expected proportions and geometric relationships.

Joint connections form an anatomical graph. A joint may connect to multiple other joints.

Expected connection lengths are defined in the scene-normalized coordinate space. Environmental object scaling and character-to-object spatial references are deferred to future development.

A default tolerance of ±10% applies to both connection lengths and explicitly supplied angle constraints. The tolerance should remain configurable in future implementations.

Angle constraints must be explicitly supplied. Mosel must not automatically derive them from a reference pose. Missing angle constraints remain undefined and impose no additional restriction.

#### 2.2.2 Constraint Handling

Mosel checks proposed movements against applicable constraints before and during adjustment.

The preferred behaviour is to make the smallest necessary adjustment while preserving the original pose and satisfying the requested movement.

However, user intent takes precedence over anatomical constraints.

If a requested movement violates a constraint:

- Mosel attempts to perform the requested movement.
- It generates a warning identifying the affected constraints.
- It does not silently discard or reinterpret the request.
- Any resulting violations are reported.

Constraint warnings and violations use the existing logging configuration.

If the character constraints themselves are invalid, missing where required, or contradictory, generation must stop before pose retrieval. Mosel must report the problem rather than invent or arbitrarily modify constraints.

Constraint updates are supported during an ongoing interaction. Updated constraints must be validated before replacing the active set. Invalid updates must not replace the last valid constraints.

Each valid update creates a new constraint version.

#### 2.2.3 Skeleton Definitions

Skeleton definitions are independent, versioned structures.

Each definition specifies:

- Unique skeleton identifier and version.
- Available joints and their stable identifiers.
- Anatomical connections between joints.
- Joint relationships and anatomical regions.
- Required and optional joints.
- Applicable coordinate conventions.
- Compatibility requirements.

Connections are represented as a graph rather than assuming a strict parent-child hierarchy. Parent-child relationships may exist as supplementary metadata but do not replace the authoritative connection graph.

The initial implementation uses a standard human skeleton. The architecture must support additional skeleton definitions, including non-human and community-created structures.

Character constraints must be compatible with the selected skeleton definition.

Skeleton definitions must not be duplicated inside every pose. Poses reference the relevant skeleton identifier and version.

#### 2.2.4 Skeleton Switching

Mosel should support changing a character's skeleton definition during an ongoing scene.

For the initial implementation, switching is instantaneous.

Where possible, Mosel should preserve compatible parts of the character's existing pose when changing skeleton definitions.

It must not assume that joints from different skeletons are interchangeable. Any mapping between incompatible structures must be explicitly defined or handled separately.

The new skeleton and its associated constraints must be validated before subsequent processing.

The eventual 3D architecture should allow the character's anatomical structure to be replaced without destroying the surrounding scene or scenario. This is a future capability, not a requirement for the initial implementation.

### 2.3 Pose Library

The pose library stores reusable complete poses in Mosel's canonical anatomical representation.

Its responsibilities include:

- Storing and retrieving poses.
- Maintaining pose metadata.
- Supporting namespaced identifiers.
- Providing searchable descriptions, categories, tags and aliases.
- Referencing compatible skeleton definitions.
- Supporting independently distributed community pose packs.

The library must remain separate from the processing logic so that it can be extended without modifying Mosel Core.

The original library pose must remain unchanged when adjustments are performed. Adjustments operate on temporary or versioned copies.

### 2.4 Character Constraints

Character-specific anatomical constraints are separate from both skeleton definitions and pose data.

The character constraint data describes the expected geometric proportions and relationships for a particular character.

The LLM extracts explicitly supplied information from the character card and passes it to Mosel Core in a structured format.

Mosel Core validates the information against the selected skeleton and uses it during pose processing.

Missing measurements must not be invented. Missing angle constraints remain undefined.

Character constraints can change dynamically, including during transformations or other scenario changes.

### 2.5 Output Adapters

Output adapters convert Mosel's canonical anatomical representation into the format required by the selected output system.

Responsibilities include:

- Accepting Mosel's canonical representation.
- Checking compatibility with the target format.
- Mapping supported joints and attributes.
- Converting coordinate conventions.
- Generating the target output.
- Reporting information that was omitted, simplified or approximated.

Adapters must not interpret natural-language prompts, retrieve poses or perform Mosel's internal anatomical adjustments.

Each adapter must disclose information it cannot preserve.

A conversion failure must stop the conversion and generate a descriptive error. Mosel must not silently produce invalid or misleading output.

Adapter compatibility is checked using declared adapter versions, supported Mosel schema versions and target format versions.

Incompatible adapters must be unavailable for processing, with a descriptive error identifying the mismatch.

Adapters are independently installed and selected. The initial Mosel distribution includes the default OpenPose adapter and everything required for its initial functionality. Additional adapters may be installed manually.

### 2.6 ComfyUI Integration

ComfyUI is Mosel's host environment.

It provides:

- Node-based workflow integration.
- Component connectivity.
- User-facing configuration.
- Input and output handling.
- Logging integration.

Mosel should use ComfyUI's native node input/output system for communication between externally exposed components.

Internal functionality should use shared Python modules and classes rather than unnecessarily converting data between formats.

Mosel should define its own structured data type for the canonical anatomical representation.

This prevents internal processing from being tied to OpenPose images, JSON exports or other target-specific formats.

## 3. Data Architecture

### 3.1 Canonical Anatomical Representation

All internal pose processing uses a common, output-independent anatomical representation.

The representation includes:

- Joint coordinates.
- Joint states.
- Skeleton reference.
- Pose identity and relevant metadata.
- Character constraint reference where applicable.

Runtime coordinates use NumPy `float32` arrays.

The coordinate array uses the shape `(number_of_joints, 3)`, allowing three coordinate values to be stored from the initial implementation.

The representation mode determines whether the system operates in 2D or 3D. In 2D mode, Z is stored but inactive and ignored by 2D processing.

The canonical representation must not depend on the selected output adapter.

### 3.2 Data Transfer

Mosel should pass structured data objects directly between components through ComfyUI's node connections.

Data should be passed by reference where possible, avoiding unnecessary copying, serialization and conversion.

When modification is required, Mosel should use copy-on-write behaviour so that the original library pose and previous versions remain unchanged.

JSON is used for persistent pose library storage. OpenPose-specific JSON is generated only when required by the corresponding output adapter.

### 3.3 Skeleton and Coordinate References

Skeleton definitions and coordinate-system definitions are maintained separately and referenced by identifier and version.

Individual poses must not duplicate these definitions.

This reduces unnecessary data duplication and allows skeleton and coordinate-system definitions to evolve independently.

### 3.4 Processing Reports

Processing reports are separate from the canonical pose data.

They may include:

- Retrieval relevance.
- Unmatched requirements.
- Adjustment results.
- Constraint warnings.
- Validation results.
- Adapter conversion reports.
- Errors and processing limitations.

This keeps processing information separate from the anatomical representation.

### 3.5 Versioning and History

Adjustments create new pose versions referencing their previous versions.

Version information should identify:

- Version identifier.
- Previous version reference.
- Adjustment performed.
- Responsible component.
- Relevant configuration or parameters.
- Resulting pose.

Unchanged data may be shared between versions, with only modified data copied.

Character constraint updates also create new versions, preserving the previous valid state.

History retention follows the existing logging configuration.

## 4. Processing and State Management

### 4.1 Processing Responsibilities

The general processing flow is:

1. User provides a natural-language request.
2. The LLM interprets the request and produces structured requirements.
3. Character constraints and relevant skeleton information are validated.
4. Mosel Core retrieves the best-matching complete pose.
5. Mosel Core performs requested adjustments when supported.
6. Mosel Core validates the resulting representation.
7. The selected output adapter converts the representation.
8. The resulting output and applicable processing reports are returned.

The initial implementation focuses on complete-pose retrieval. Pose adjustment and other capabilities are introduced progressively.

### 4.2 State Separation

Mosel should maintain a clear distinction between three categories of state:

**Scene State**
- Environment information.
- Scene-level positioning and scale.
- Objects and their spatial relationships.
- Future camera information.

**Character State**
- Selected skeleton definition.
- Character constraints.
- Current pose.
- Relevant character-specific information.

**Temporary Processing State**
- Intermediate retrieval results.
- Temporary pose copies.
- Adjustment calculations.
- Validation results.
- Processing reports.

This separation supports future persistent 3D scene functionality without requiring the initial implementation to contain a complete scene-management system.

### 4.3 Logging

Mosel reuses the existing logging configuration:

- None: No processing history is retained.
- Temporary: Retains the most recent execution.
- Save to output: Preserves processing history with the generated output.

Constraint warnings, validation results, retrieval information and adapter reports should follow this configuration.

Logging must not introduce a separate reporting system for individual features.

## 5. User Interface and Configuration

Mosel should provide a simple default interface while allowing advanced users to expose its modular functionality.

### 5.1 Simple Interface

The default interface should present a straightforward Mosel workflow without requiring users to manage individual internal operations.

### 5.2 Advanced and Modular Interface

An advanced presentation should allow users to expose individual operations, including:

- LLM interpretation.
- Pose retrieval.
- Pose adjustment.
- Validation.
- Canonical pose output.

Both presentations must use the same underlying Mosel Core and data interfaces. Exposing additional functionality must not create separate implementations of the same operations.

### 5.3 Configuration

Configuration should provide sensible defaults and avoid overwhelming new users.

Common settings should be available where applicable, while adapter-specific and advanced settings should be grouped separately.

Configuration must not silently alter the original canonical representation.

## 6. Component Responsibility Principles

Mosel follows these principles:

1. The LLM interprets user intent; Mosel Core performs anatomical processing.
2. Mosel Core owns internal pose retrieval, adjustment and validation.
3. The canonical anatomical representation remains independent of output formats.
4. Output adapters perform conversion, not pose interpretation or construction.
5. Original library data remains unchanged by processing.
6. Components should communicate through structured data rather than unnecessary serialization.
7. Components should remain independently replaceable where practical.
8. Unsupported operations and compatibility problems must be reported explicitly.
9. User intent takes precedence over anatomical constraints, with violations reported.
10. Future functionality must not unnecessarily complicate the initial implementation.

## 7. Initial Implementation Scope

The initial implementation should establish the architecture before expanding its capabilities.

Initial functionality includes:

- ComfyUI-hosted Mosel integration.
- Replaceable LLM integration.
- Mosel Core.
- Canonical anatomical data structures.
- Standard human skeleton definition.
- Complete-pose library and retrieval.
- Character constraint representation and validation.
- Default OpenPose output adapter.
- Structured processing reports.
- Configurable logging.
- Simple and advanced workflow presentation.

Future capabilities include:

- More detailed anatomical skeletons.
- Additional human and non-human skeleton definitions.
- More advanced pose adjustment.
- Additional output adapters.
- Community-created skeleton and pose packs.
- Persistent 3D scene representation.
- Scene object spatial references and scaling.
- Camera and perspective manipulation.
- Skeleton replacement and more advanced character transformations.
- Gradual skeletal transformations.

These future capabilities should remain compatible with the core architectural principles without being required for the initial release.
