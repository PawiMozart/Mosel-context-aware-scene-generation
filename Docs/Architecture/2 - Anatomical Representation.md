# 02 — Anatomical Representation

## 1. Purpose

This document defines how Mosel represents anatomy, including:

- Skeleton definitions and versioning.
- Anatomical landmarks and their connections.
- Primary body representation.
- Anatomical detail sets.
- Attachment and orientation conventions.
- Landmark position and visibility states.
- Character-specific anatomical constraints.

The skeleton provides a consistent anatomical structure that can be used across multiple poses, pose libraries and character constraint sets.

Coordinate conventions, orientation fields and framing are defined in Document 03 — Coordinate System. Pose construction and adjustment procedures are defined in Document 05 — Pose Construction.

## 2. Skeleton structure

### 2.1. Connection graph

Mosel represents a skeleton as a graph consisting of anatomical landmarks and connections between those landmarks.

A landmark may have multiple connections. Connections may form closed loops.

For example, the sternum, neck and shoulders form a connected structure in which each shoulder connects to both the neck and sternum.

The skeleton is not a strict parent-child hierarchy.

Anatomical connectivity does not establish a permanent transformation hierarchy. When adjusting a landmark, Mosel may temporarily select one connection as a geometric reference while accounting for its other connections.

The adjustment procedure is defined in Document 05.

### 2.2. Levels of anatomical detail

Mosel distinguishes between:

- **Primary body representation:** Major anatomical landmarks and their connections.
- **Detail sets:** Additional landmarks and connections representing more detailed anatomical structures.

This is a hierarchy of anatomical detail, not a hierarchy of transformations.

Examples of detail sets include the face, hands and feet.

A detail set extends the primary skeleton through a defined attachment convention.

### 2.3. Terminology

| Term | Definition |
|---|---|
| Skeleton | A versioned anatomical graph defining landmarks, connections and attachment conventions. |
| Landmark | An individually identifiable anatomical reference position. |
| Connection | A defined relationship between two landmarks. |
| Body part | An anatomical structure, such as a hand or foot. |
| Detail set | A collection of landmarks and connections representing a more detailed anatomical structure. |
| Pose component | A reusable partial pose, such as crossed legs or raised arms. |
| Character constraints | Character-specific measurements, proportions and angular constraints. |

Detail sets describe anatomy. Pose components describe reusable arrangements of anatomy.

Pose component retrieval and composition are outside the initial implementation.

## 3. Skeleton definitions

### 3.1. Skeleton identity

Every skeleton definition must have a stable name and version.

The default Mosel skeleton will be identified as:

- **Name:** Mosel Human
- **Initial version:** 1.0

A skeleton definition specifies:

- Available landmarks and their stable identifiers.
- Anatomical definitions of landmarks.
- Required and optional landmarks.
- Connections between landmarks.
- Supported detail sets.
- Attachment conventions.
- Default reference proportions.

A pose must identify the skeleton definition and version it uses.

Different skeleton definitions may be supplied by Mosel or by third-party pose packs.

### 3.2. Landmark identifiers

Each landmark must have a unique identifier within its skeleton definition.

Identifiers should be stable, descriptive and machine-readable.

Examples:

- `sternum`
- `left_shoulder`
- `right_elbow`
- `left_wrist`
- `right_ankle`

Landmark identifiers must not depend on their current coordinates or the character's facing direction.

Changes to landmark meaning or connectivity must be reflected in the skeleton definition's version.

### 3.3. Anatomical left and right

Left and right always refer to the character's own anatomical left and right.

They do not refer to the viewer's perspective or the left and right sides of the image.

A character facing the viewer will normally have their anatomical left shoulder on the viewer's right.

A character facing away from the viewer will normally have their anatomical left shoulder on the viewer's left.

Facing direction must not change landmark identifiers.

Facing direction is stored as pose metadata and is defined further in Document 03.

### 3.4. Required and optional landmarks

A landmark may be required or optional within its skeleton definition or detail set.

- **Required:** The landmark must have a recorded position state and visibility state.
- **Optional:** The landmark may be absent from the pose data.

A required landmark does not necessarily need known coordinates.

For example, a required ankle landmark may have an unavailable position because its location cannot be determined from the source pose.

A landmark with an unavailable position is different from a landmark that does not exist in the skeleton definition.

The primary landmarks listed in Section 4.1 are required.

Each detail set must explicitly declare its required and optional landmarks.

For the hand detail set, all 21 landmark identifiers form the defined layout. When the hand detail set is included in a pose, all 21 must have recorded states, although their positions may be unavailable.

The facial detail set permits optional landmarks.

## 4. Primary body representation

### 4.1. Primary landmarks

The default skeleton uses the following primary landmarks.

| Landmark identifier | Anatomical definition |
|---|---|
| `head` | Central reference point of the head, used for general head placement. |
| `neck` | Base of the neck, where it meets the upper torso. |
| `sternum` | Central upper chest reference on the breastbone. |
| `spine` | Mid-torso reference between the sternum and tailbone. |
| `tailbone` | Central pelvic reference at the base of the spine, between the hips. |
| `left_shoulder` | Left shoulder joint. |
| `right_shoulder` | Right shoulder joint. |
| `left_elbow` | Left elbow joint. |
| `right_elbow` | Right elbow joint. |
| `left_wrist` | Left wrist joint, connecting the forearm and hand. |
| `right_wrist` | Right wrist joint, connecting the forearm and hand. |
| `left_hip` | Left hip joint. |
| `right_hip` | Right hip joint. |
| `left_knee` | Left knee joint. |
| `right_knee` | Right knee joint. |
| `left_ankle` | Left ankle joint, connecting the lower leg and foot. |
| `right_ankle` | Right ankle joint, connecting the lower leg and foot. |

These landmarks form the required primary structure of the default skeleton.

Hands, feet and facial landmarks are represented through detail sets rather than replacing the primary wrist, ankle or head landmarks.

### 4.2. Torso representation

The torso is represented using the neck, sternum, spine and tailbone landmarks, together with the shoulders and hips.

The sternum provides a central upper chest reference.

The spine provides a mid-torso reference, while the tailbone provides a central pelvic reference.

The primary skeleton can represent a simplified change in torso direction, including leaning and a single bend.

A single spine landmark cannot accurately represent complex spinal curvature, an S-shaped spine or detailed spinal twisting.

Such representations may require additional landmarks or future skeleton definitions.

### 4.3. Primary connection table

The following table defines the complete primary connection graph for Mosel Human 1.0.

Each connection is listed once. Connections are bidirectional and do not establish parent-child relationships.

| Landmark A | Landmark B |
|---|---|
| `head` | `neck` |
| `neck` | `sternum` |
| `neck` | `left_shoulder` |
| `neck` | `right_shoulder` |
| `sternum` | `left_shoulder` |
| `sternum` | `right_shoulder` |
| `sternum` | `spine` |
| `spine` | `tailbone` |
| `tailbone` | `left_hip` |
| `tailbone` | `right_hip` |
| `left_shoulder` | `left_elbow` |
| `right_shoulder` | `right_elbow` |
| `left_elbow` | `left_wrist` |
| `right_elbow` | `right_wrist` |
| `left_hip` | `left_knee` |
| `right_hip` | `right_knee` |
| `left_knee` | `left_ankle` |
| `right_knee` | `right_ankle` |

The neck-to-sternum connection is explicitly part of the graph.

The shoulder connections form closed loops with the neck and sternum.

Any additional connections must be explicitly declared in the relevant skeleton definition.

### 4.4. Connection behaviour

A connection defines a relationship between two landmarks.

Connections may be used to evaluate:

- Expected segment length.
- Relative direction.
- Angular relationships with other connections.
- Anatomical consistency.
- Geometric adjustment.

A connection does not automatically determine which landmark should move when another landmark is adjusted.

When a landmark has multiple connections, all affected connections must be considered during validation and adjustment.

The selection of temporary reference connections is a processing responsibility defined in Document 05.

## 5. Anatomical detail sets

### 5.1. Purpose

Detail sets extend the primary skeleton with more specific anatomical structures.

The initial anatomical design defines:

- Facial detail set.
- Left and right hand detail sets.
- Left and right foot detail sets.

Their implementation may be introduced incrementally.

A detail set must define its landmarks, internal connections, attachment point, orientation reference and scale reference.

### 5.2. Facial detail set

The head remains a primary landmark.

The facial detail set provides optional landmarks for more detailed head orientation and output compatibility.

| Landmark identifier | Anatomical definition |
|---|---|
| `nose` | Nose reference point. |
| `left_eye` | Centre of the character's left eye. |
| `right_eye` | Centre of the character's right eye. |
| `left_ear` | Left ear reference point. |
| `right_ear` | Right ear reference point. |

The facial detail set attaches to `head`.

Its connections are:

| Landmark A | Landmark B |
|---|---|
| `head` | `nose` |
| `head` | `left_eye` |
| `head` | `right_eye` |
| `head` | `left_ear` |
| `head` | `right_ear` |

These landmarks are optional.

Their absence does not invalidate the primary head landmark.

An output adapter may use available facial landmarks when converting to a format such as OpenPose.

If an adapter approximates a missing landmark, that approximation must be reported. It must not be presented as an original landmark supplied by Mosel.

### 5.3. Hand detail set

The hand attaches to the primary wrist landmark.

Each hand uses a 21-point layout consisting of:

- One wrist landmark.
- Four thumb landmarks.
- Four index finger landmarks.
- Four middle finger landmarks.
- Four ring finger landmarks.
- Four little finger landmarks.

The wrist is shared with the primary skeleton and must not be represented as a separate, independently positioned landmark.

The following identifiers use `{side}` to represent either `left` or `right`.

| Landmark | Anatomical definition |
|---|---|
| `{side}_wrist` | Wrist attachment point. |
| `{side}_thumb_cmc` | Thumb base at the palm. |
| `{side}_thumb_mcp` | Thumb knuckle. |
| `{side}_thumb_ip` | Thumb interphalangeal joint. |
| `{side}_thumb_tip` | Thumb tip. |
| `{side}_index_mcp` | Index finger knuckle. |
| `{side}_index_pip` | Index finger proximal interphalangeal joint. |
| `{side}_index_dip` | Index finger distal interphalangeal joint. |
| `{side}_index_tip` | Index finger tip. |
| `{side}_middle_mcp` | Middle finger knuckle. |
| `{side}_middle_pip` | Middle finger proximal interphalangeal joint. |
| `{side}_middle_dip` | Middle finger distal interphalangeal joint. |
| `{side}_middle_tip` | Middle finger tip. |
| `{side}_ring_mcp` | Ring finger knuckle. |
| `{side}_ring_pip` | Ring finger proximal interphalangeal joint. |
| `{side}_ring_dip` | Ring finger distal interphalangeal joint. |
| `{side}_ring_tip` | Ring finger tip. |
| `{side}_little_mcp` | Little finger knuckle. |
| `{side}_little_pip` | Little finger proximal interphalangeal joint. |
| `{side}_little_dip` | Little finger distal interphalangeal joint. |
| `{side}_little_tip` | Little finger tip. |

The full layout is defined internally so that the hand can be represented independently of an output adapter.

When the hand detail set is included, all 21 landmark states must be recorded. Known coordinates are not required for every landmark.

### 5.4. Hand connections

The following connections apply independently to each hand.

| Landmark A | Landmark B |
|---|---|
| `{side}_wrist` | `{side}_thumb_cmc` |
| `{side}_thumb_cmc` | `{side}_thumb_mcp` |
| `{side}_thumb_mcp` | `{side}_thumb_ip` |
| `{side}_thumb_ip` | `{side}_thumb_tip` |
| `{side}_wrist` | `{side}_index_mcp` |
| `{side}_index_mcp` | `{side}_index_pip` |
| `{side}_index_pip` | `{side}_index_dip` |
| `{side}_index_dip` | `{side}_index_tip` |
| `{side}_wrist` | `{side}_middle_mcp` |
| `{side}_middle_mcp` | `{side}_middle_pip` |
| `{side}_middle_pip` | `{side}_middle_dip` |
| `{side}_middle_dip` | `{side}_middle_tip` |
| `{side}_wrist` | `{side}_ring_mcp` |
| `{side}_ring_mcp` | `{side}_ring_pip` |
| `{side}_ring_pip` | `{side}_ring_dip` |
| `{side}_ring_dip` | `{side}_ring_tip` |
| `{side}_wrist` | `{side}_little_mcp` |
| `{side}_little_mcp` | `{side}_little_pip` |
| `{side}_little_pip` | `{side}_little_dip` |
| `{side}_little_dip` | `{side}_little_tip` |
| `{side}_index_mcp` | `{side}_middle_mcp` |
| `{side}_middle_mcp` | `{side}_ring_mcp` |
| `{side}_ring_mcp` | `{side}_little_mcp` |

The connections across the knuckles describe the palm's structure.

These connections are part of Mosel's anatomical graph. An output adapter may omit connections that are not supported by its target format, but must disclose the loss of relevant information.

### 5.5. Foot detail set

The foot attaches to the primary ankle landmark.

The foot detail set may contain:

- Heel landmarks.
- Ball-of-foot landmarks.
- Toe landmarks.

Toes belong to the foot detail set and are not a separate anatomical detail set.

The ankle remains part of the primary skeleton.

The precise foot landmark layout and internal connections must be defined by the applicable skeleton version before the foot detail set is implemented.

That definition must also identify which foot landmarks are required and which are optional.

The primary skeleton remains usable without detailed feet.

## 6. Attachment conventions

### 6.1. General attachment rules

A detail set must define how it attaches to the primary skeleton.

An attachment requires more than a position.

Each detail set must specify:

- **Anchor:** The landmark at which the detail set attaches.
- **Orientation reference:** The anatomical direction against which its orientation is measured.
- **Scale reference:** The measurement or proportion governing its size.
- **Local orientation:** The detail set's rotation or direction relative to its reference.
- **Additional orientation metadata:** Information that cannot be determined from the attachment position alone.

Detail sets must not assume a fixed screen orientation.

Document 03 defines the representation of orientation metadata, including allowed values, units, reference frames, rotation direction and unavailable values.

These conventions must be defined before the corresponding attachment fields are implemented.

### 6.2. Hand attachment

The hand attaches at the wrist.

The forearm connection between the elbow and wrist provides the reference direction for hand orientation.

The hand may rotate relative to the forearm. It must not be forced to remain collinear with it.

Hand scale is determined using explicitly supplied character measurements where available.

Otherwise, Mosel uses the default hand proportions defined by the applicable skeleton version.

Palm orientation must be represented separately where required.

A wrist position and forearm direction alone cannot determine whether the palm faces towards the viewer, away from the viewer or sideways.

The hand attachment convention must support:

- Wrist position.
- Forearm reference direction.
- Hand rotation relative to the forearm.
- Hand scale.
- Palm-facing orientation.

Missing orientation information must not be treated as known.

The representation of hand rotation and palm-facing orientation is defined in Document 03.

### 6.3. Foot attachment

The foot attaches at the ankle.

The lower-leg connection between the knee and ankle provides the reference direction.

Foot orientation is measured relative to the lower leg.

Foot scale is determined using explicitly supplied character measurements where available.

Otherwise, Mosel uses the default foot proportions defined by the applicable skeleton version.

The foot may rotate independently of the lower leg.

The attachment convention must distinguish the foot's direction from the direction of the lower leg.

The representation of foot orientation is defined in Document 03.

### 6.4. Facial attachment

The facial detail set attaches to the head landmark.

The head-to-neck connection provides a reference direction for the head.

Facial scale is determined using explicitly supplied character measurements where available.

Otherwise, Mosel uses the default head proportions defined by the applicable skeleton version.

Head orientation must be represented independently of body facing direction.

A character may turn or tilt their head without changing the orientation of their torso.

The facial attachment convention must support:

- Head position.
- Head-to-neck reference direction.
- Independent head orientation.
- Facial scale.

The representation of head orientation is defined in Document 03.

The head landmark alone is insufficient to determine the positions of the eyes, ears and nose.

Missing facial landmarks must remain unavailable unless explicitly approximated by a supported processing or conversion operation.

### 6.5. Attachment and adjustment

Attachment conventions define anatomical relationships and local reference frames.

They do not establish permanent parent-child transformations.

When a primary landmark moves, Mosel must account for its attached detail sets according to their attachment conventions.

The geometric procedure for moving or adjusting those detail sets is defined in Document 05.

### 6.6. Default proportions

Each skeleton definition must provide default reference proportions for the anatomical structures it supports.

These proportions provide a baseline for:

- Primary connection lengths.
- Hand scale.
- Foot scale.
- Head and facial scale.
- Other supported detail set proportions.

Character-specific measurements override the corresponding default proportions where explicitly supplied.

Where character measurements are absent, Mosel retains the skeleton's default reference proportions.

Default proportions must not be represented as measurements extracted from the character card.

The numerical values and units of the default proportions belong to the versioned skeleton definition.

## 7. Landmark availability and visibility

### 7.1. Independent landmark states

Each recorded landmark has two independent states:

- **Position state:** Whether its anatomical position is known.
- **Visibility state:** Whether it is intended to be shown in the pose output.

These states must not be combined into a single field.

A landmark may have a known position while being intentionally hidden.

### 7.2. Position state

| State | Meaning |
|---|---|
| `KNOWN` | A valid landmark position is supplied. |
| `UNAVAILABLE` | The landmark's position is unknown or has not been supplied. |

Only landmarks with a `KNOWN` position state may be interpreted as valid anatomical coordinates.

A missing landmark must not be represented as a valid landmark at the coordinate origin.

If the internal data format requires a fixed-size coordinate array, the position state determines whether a coordinate is meaningful.

A placeholder coordinate must never be interpreted as an actual anatomical position.

### 7.3. Visibility state

| State | Meaning |
|---|---|
| `SHOWN` | The landmark is intended to be included in the pose output when its position is available. |
| `HIDDEN` | The landmark is intentionally excluded from the pose output. |

Visibility does not determine whether the landmark's position is known.

For example, a character's ankles may have known positions but be intentionally hidden behind a counter.

Mosel may retain their coordinates internally while excluding them from the output.

A landmark marked `SHOWN` but with an `UNAVAILABLE` position cannot be emitted as a valid coordinate.

An adapter must respect the visibility state and must not treat an unavailable position as known.

### 7.4. Framing and clipping

Clipping is a consequence of framing and canvas dimensions.

It must not change a landmark's stored position state or visibility state.

A landmark may be:

- Known and shown, but outside the current canvas.
- Known and hidden, while remaining inside the canvas.
- Known and shown, within the canvas.

These are distinct conditions.

Changing the canvas dimensions or framing must not permanently alter the underlying anatomical pose.

Framing and clipping are defined in Document 03.

### 7.5. Missing detail

Mosel must not silently invent missing anatomical landmarks.

For example, a pose containing a wrist but no finger landmarks does not contain a defined hand pose.

A downstream image model may attempt to generate a complete hand from the available conditioning, but Mosel must not claim that the hand's geometry has been specified.

If an adapter or supported processing operation approximates missing landmarks, the approximation must be reported separately from the original pose data.

## 8. Character constraints

### 8.1. Separation from skeleton definitions

A skeleton defines anatomical structure and connectivity.

Character constraints define the proportions and measurements of a particular character.

These must remain separate.

Multiple characters may use the same skeleton while having different limb lengths, shoulder widths, head proportions or other measurements.

### 8.2. Supported constraints

Character constraints may include:

- Expected connection lengths.
- Relative body proportions.
- Expected angles between connected segments.
- Permitted variation in lengths and angles.
- Detail set proportions.

Character measurements may be supplied explicitly through a character card and interpreted by the language model into structured constraints.

Mosel Core is responsible for validating and applying those constraints.

The language model must not invent measurements that were not supplied.

Where character-specific measurements are absent, the skeleton's default reference proportions apply.

### 8.3. Angular relationships

An angular constraint is defined using two connections that meet at a common landmark.

For example, an elbow angle may be defined using the shoulder-to-elbow and elbow-to-wrist connections.

Because the skeleton is a graph, a landmark may participate in multiple angular relationships.

These relationships do not require a permanent parent landmark.

An angle measured from projected 2D landmarks may differ from the underlying anatomical angle.

A projected angle must not automatically be treated as the true anatomical joint angle.

The interpretation and validation of projected angles are subject to the limitations described in Section 8.4.

### 8.4. Two-dimensional representation

An anatomical connection's projected 2D length may be shorter than its expected anatomical length because of foreshortening.

Similarly, the projected angle between two connections may differ from their underlying anatomical angle.

Neither a shorter projected connection nor a distorted projected angle is automatically an anatomical violation.

The representation must distinguish between:

- Anatomical expectations.
- Measurements observable in the 2D projection.

Where the available data cannot establish whether an anatomical constraint has been violated, Mosel must not treat the projected measurement alone as conclusive evidence.

Detailed perspective simulation and 3D anatomical validation remain future capabilities.

### 8.5. Constraint conflicts

Invalid or internally contradictory character constraint sets must be reported before they are used for pose processing.

A structurally valid pose that conflicts with an anatomical expectation is a separate case.

When an explicitly requested pose conflicts with an anatomical expectation, Mosel should preserve the user's requested intent and report the violation.

The validation and adjustment procedures are defined in Documents 05 and 07.

## 9. Skeleton compatibility and versioning

A pose must reference the skeleton definition and version for which it was created.

A character constraint set must identify the skeleton structure to which its constraints apply.

A detail set must be compatible with the skeleton's landmark identifiers and attachment conventions.

When switching skeleton definitions, Mosel must not assume that identically positioned landmarks have identical anatomical meanings.

Compatible landmarks may be transferred using explicit mappings.

Unsupported or unmapped information must be reported.

The original pose data should remain available rather than being silently overwritten by a conversion.

## 10. Initial implementation scope

The initial implementation focuses on complete-pose retrieval using a single subject and a compatible primary skeleton.

The anatomical representation is designed to support detail sets and character constraints, but these capabilities do not all need to be implemented before retrieval can be evaluated.

The initial OpenPose adapter must convert the available supported landmarks into its target format and report relevant omissions or unsupported information.

The following capabilities may be introduced incrementally:

- Detailed hand representation.
- Detailed facial representation.
- Detailed foot representation.
- Character-specific geometric adjustment.
- Pose component retrieval and composition.
- Additional skeleton definitions.
- Three-dimensional anatomical representation.

The skeleton's structure must remain independent of the output adapter.

OpenPose compatibility is an output capability, not the definition of Mosel's internal anatomy.

## 11. Related documents

- **01 — Architecture Overview:** System responsibilities and design principles.
- **03 — Coordinate System:** Coordinate conventions, orientation fields, allowed values, rotation direction, scale, facing direction, framing and landmark positioning.
- **04 — Pose Library Design:** Pose storage, skeleton references and library organisation.
- **05 — Pose Construction:** Retrieval, geometric adjustment and connection handling.
- **06 — Output Compatibility:** Landmark mapping, conversion and information loss.
- **07 — Validation and Testing:** Structural validation, anatomical expectations and evaluation.
- **08 — Software Architecture:** Skeleton loading, data structures and module interfaces.
