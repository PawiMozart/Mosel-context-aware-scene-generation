# 02 — Anatomical Representation

## 1. Purpose

This document defines how Mosel represents the human body internally, including its landmarks, connections, anatomical detail sets, and character-specific proportions.

The anatomical representation is independent of any output format. Mosel Core operates on its own representation, while adapters translate that representation into the requirements of external systems.

The initial implementation focuses on a single human subject in a 2D environment.

## 2. Core Principles

- The skeleton is represented as a graph of landmarks and connections, not a rigid hierarchy.
- A landmark may connect to multiple other landmarks.
- Connections define structural relationships, not permanent parent-child transformations.
- The primary skeleton represents the body's main structure.
- Detail sets provide additional anatomical resolution without unnecessarily complicating the primary skeleton.
- Character-specific measurements can constrain proportions and geometry.
- The internal representation must not be limited by the capabilities of a particular output adapter.

## 3. Skeleton Definitions

A skeleton definition describes the landmarks, connections, and default proportions used by a pose.

Each skeleton definition must have:
- A unique identifier.
- A version number.
- A defined set of landmarks.
- A defined set of connections.
- Default anatomical proportions.
- Supported detail sets.

Poses reference a specific skeleton definition and version. Changes to a skeleton definition must not silently alter existing poses.

The initial default skeleton is **Mosel Human v1.0**.

## 4. Primary Skeleton

### 4.1 Primary Landmarks

The primary skeleton contains the following landmarks:

| Anatomical region | Landmarks |
|---|---|
| Head and neck | Head, neck |
| Torso | Sternum, spine, tailbone |
| Arms | Left/right shoulder, elbow, wrist |
| Legs | Left/right hip, knee, ankle |

All primary landmarks must have recorded position and visibility states.

### 4.2 Connections

The primary skeleton uses the following graph connections:

- Head – neck
- Neck – sternum
- Neck – left shoulder
- Neck – right shoulder
- Sternum – left shoulder
- Sternum – right shoulder
- Sternum – spine
- Spine – tailbone
- Tailbone – left hip
- Tailbone – right hip
- Left shoulder – left elbow
- Right shoulder – right elbow
- Left elbow – left wrist
- Right elbow – right wrist
- Left hip – left knee
- Right hip – right knee
- Left knee – left ankle
- Right knee – right ankle

These connections define the default structural graph. Additional connections may be introduced by future skeleton definitions.

### 4.3 Anatomical Interpretation

The sternum represents the upper central torso landmark.

The spine represents the mid-torso position between the sternum and tailbone. A single spine landmark allows simplified bending but does not represent detailed spinal curvature or twisting.

The tailbone acts as the lower central torso landmark and connects to both hips.

The neck is an explicit landmark connecting the head, sternum, and shoulders.

Left and right always refer to the subject's own anatomical sides, not the viewer's perspective.

## 5. Anatomical Detail Sets

Detail sets provide additional landmarks and connections for specific anatomical regions.

They attach to the primary skeleton through defined anchor landmarks. They may have their own internal connections and orientation information.

The initial detail sets are:
- Hand
- Foot
- Face

### 5.1 Hand Detail Set

The hand is represented as a connected graph consisting of a wrist anchor, palm outline landmarks, an additional palm landmark, finger joints, and finger tips.

The hand detail set contains **17 landmarks in total**, including the wrist shared with the primary skeleton. It therefore introduces 16 additional landmarks.

#### Landmark Structure

The landmarks are divided into the following groups:

**Wrist**
- `wrist`: Shared with the primary skeleton.

**Palm outline landmarks**
- `thumb-outline`
- `index-outline`
- `middle-outline`
- `ring-outline`
- `little-outline`

These landmarks define the outline and structure of the palm. They provide distinct reference points for the placement and shape of the digits.

**Additional palm landmark**
- `thumb-index`

This landmark sits between the thumb and index regions. It provides an additional structural distinction in the palm, helping Mosel preserve the shape of the hand and reduce deformation during pose construction and adjustment.

It is a deliberate structural landmark and must not be removed as redundant.

**Finger joints**

Each digit has one finger joint:
- Thumb joint
- Index joint
- Middle joint
- Ring joint
- Little joint

**Finger tips**

Each digit has one corresponding tip landmark:
- Thumb tip
- Index tip
- Middle tip
- Ring tip
- Little tip

#### Connections

The hand is a connected graph.

Its connections must preserve:
- The wrist attachment to the palm structure.
- The connections between palm outline landmarks.
- The additional `thumb-index` landmark and its relationship to the surrounding palm structure.
- The connection between each digit's palm outline landmark and its finger joint.
- The connection between each finger joint and its corresponding tip.

The exact graph topology follows the hand architecture diagram. The palm outline is not represented as five independent finger chains extending directly from the wrist.

#### Attachment and Orientation

The hand attaches to the primary skeleton at the shared wrist landmark.

The forearm direction provides the hand's reference orientation.

Hand rotation relative to the forearm and palm-facing direction are stored separately. This allows the hand to rotate independently without requiring changes to the arm's underlying pose.

Hand scale uses character-specific measurements when available, otherwise the default proportions defined by the skeleton.

### 5.2 Foot Detail Set

The foot detail set attaches to the primary skeleton at the ankle.

It provides additional landmarks for representing the foot, including the heel, ball of the foot, and toes.

The lower leg provides the reference direction for foot orientation. Foot rotation is represented independently from the lower leg.

Foot scale uses character-specific measurements when available, otherwise the default skeleton proportions.

### 5.3 Face Detail Set

The face detail set attaches to the primary skeleton at the head.

It provides optional landmarks for representing facial structure, including the eyes, nose, and ears.

Head orientation is independent of torso and body-facing direction.

Face detail scale uses character-specific measurements when available, otherwise the default skeleton proportions.

Facial landmarks are optional and may be unavailable without invalidating the primary skeleton.

## 6. Landmark States

Landmark position and visibility are represented independently.

### 6.1 Position State

Each landmark has one of two position states:

- `KNOWN`: The landmark has a valid position.
- `UNAVAILABLE`: The landmark's position is not known or cannot currently be represented.

An unavailable landmark must not be assigned an invented or default coordinate.

### 6.2 Visibility State

Each landmark has one of two visibility states:

- `SHOWN`: The landmark is intended to be visible.
- `HIDDEN`: The landmark is intentionally not visible.

Visibility does not determine whether a position is known.

A hidden landmark may retain a known position.

A shown landmark with an unavailable position must not be emitted as though it had valid coordinates.

### 6.3 Required Landmark States

A required landmark must have both position and visibility states recorded.

This does not mean every required landmark must have a known position.

When a detail set is included, its required landmarks must have recorded states even when their positions are unavailable.

## 7. Character Constraints and Proportions

Character-specific measurements may be supplied through a character card.

These measurements can define:
- Limb lengths.
- Joint-to-joint distances.
- Body proportions.
- Relevant angular constraints.

The language model interprets character descriptions and supplied measurements into structured constraints. Mosel Core applies those constraints during pose construction and adjustment.

Mosel must not invent measurements that were not supplied or defined by the selected skeleton.

When character-specific measurements are absent, the skeleton's default proportions are used.

User-specified pose intent takes precedence over anatomical expectations. If a requested pose conflicts with an anatomical constraint, Mosel should preserve the requested intent and report the conflict as a warning.

Contradictory or invalid constraint sets must fail validation before processing.

## 8. Two-Dimensional Representation

The initial anatomical representation uses a canonical 2D coordinate system.

- Origin: `(0, 0)`
- Positive X: Right
- Positive Y: Up
- Coordinates are normalized independently of output resolution.

The representation must support framing and scaling without modifying the underlying anatomical structure.

Projected segment lengths and angles may be affected by foreshortening. A difference from expected proportions in 2D must not automatically be treated as an anatomical violation.

True 3D anatomy, depth relationships, and camera-aware validation remain future extensions.

## 9. Adapter Compatibility

The internal anatomical representation is independent of output adapters.

An adapter translates Mosel's landmarks, connections, states, and orientation information into the target format.

Adapters must disclose information they cannot represent and any approximations they introduce.

An adapter must not silently invent missing anatomical information.

A conversion failure must be logged and stop the conversion. Handling unsupported-information warnings may be configurable, but a failed conversion must not silently proceed.

## 10. Initial Scope

The initial implementation includes:
- Mosel Human v1.0 primary skeleton.
- Hand, foot, and face detail sets.
- Character-specific anatomical constraints.
- Independent landmark position and visibility states.
- 2D canonical representation.
- Default OpenPose adapter.

The initial implementation is restricted to one subject per scene.

Additional skeleton definitions, anatomical detail sets, more advanced 3D representation, and additional output adapters are future extensions.

## 11. Related Documents

- **01 — Architecture Overview:** Overall Mosel architecture and workflow.
- **03 — Coordinate System:** Coordinates, orientation fields, reference frames, units, and rotation conventions.
- **04 — Pose Library Design:** Pose storage and retrieval.
- **05 — Pose Construction:** Pose creation and geometric adjustment.
- **06 — Output Compatibility:** Adapter behaviour and conversion requirements.
- **07 — Validation and Testing:** Validation and evaluation criteria.
- **08 — Software Architecture:** Implementation and module organisation.
