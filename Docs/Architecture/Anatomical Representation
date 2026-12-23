# Anatomical Representation

## 1. Purpose

This document defines how Mosel represents the human body internally, including its skeletal landmarks, anatomical components and structural relationships.

The anatomical representation provides the foundation for pose retrieval, construction, modification and eventual conversion into formats supported by external image-generation systems.

The initial implementation will prioritise a simplified skeletal representation that can be used to construct 2D OpenPose-compatible poses.

## 2. Representation Hierarchy

Mosel will use two levels of anatomical detail.

### 2.1 Primary Skeletal Structure

The primary structure represents the complete human body using a simplified skeletal arrangement.

It provides the main anatomical landmarks required to describe overall body positioning, orientation and limb configuration.

The primary structure includes:

- Head
- Neck
- Sternum
- Spine
- Tailbone (coccyx)
- Left and right shoulders
- Left and right elbows
- Left and right wrists
- Left and right hips
- Left and right knees
- Left and right feet

The primary skeleton is intended to provide sufficient information for representing complete-body poses without requiring detailed anatomical modelling at every joint.

### 2.2 Detailed Anatomical Components

Detailed components provide additional anatomical information that is not included in the simplified primary skeleton.

Potential components include:

- Face
- Hands
- Fingers
- Feet
- Toes

These components can be developed and maintained independently before being attached to the primary skeletal structure.

This hierarchical approach allows Mosel to retrieve and construct complete-body poses first, then introduce additional anatomical detail where required.

## 3. Primary Skeletal Structure

The primary skeleton represents the main anatomical structure of the human body.

Its landmarks define the relationships between the torso, head, arms and legs.

### 3.1 Central Torso Structure

The central torso structure consists of three landmarks:

- Sternum
- Spine
- Tailbone (coccyx)

These landmarks form the following central connection:

**Sternum → Spine → Tailbone**

The spine will initially be represented by a single central node rather than multiple intermediate spine landmarks.

The sternum acts as the central upper-torso landmark. It provides a reference point for the shoulders and the upper portion of the torso.

The spine connects the sternum to the tailbone, providing additional information about torso positioning and movement, including bending, arching and coiling.

The tailbone represents the lower end of the central skeletal structure and provides a reference point for the pelvis.

### 3.2 Shoulders and Upper Limbs

The left and right shoulder landmarks branch directly from the sternum.

Each arm follows a simplified structure consisting of:

- Shoulder
- Elbow
- Wrist

The wrist acts as the terminal landmark of the simplified primary arm structure.

Detailed hand components can subsequently be attached to the corresponding wrist.

The primary skeleton does not explicitly represent the chest as a separate anatomical landmark. The image-generation model is expected to infer and generate the chest volume between the shoulders and the central torso structure.

### 3.3 Hips and Lower Limbs

The left and right hip landmarks branch from the pelvic region around the tailbone.

Each leg follows a simplified structure consisting of:

- Hip
- Knee
- Foot

The foot acts as the terminal landmark of the simplified primary leg structure.

Detailed foot and toe components can subsequently be attached to the corresponding foot landmark.

### 3.4 Head and Neck

The head and neck form the uppermost part of the primary skeletal structure.

They provide the landmarks required to represent head positioning and its relationship with the upper torso.

The neck connects the head to the upper torso region around the sternum.

Additional facial landmarks may be introduced through the detailed anatomical component system.

## 4. Detailed Anatomical Components

Detailed anatomical components extend the primary skeleton without requiring the complete-body structure to contain every anatomical landmark.

### 4.1 Hands and Fingers

The simplified primary arm structure terminates at the wrist.

A detailed hand component can be attached to this landmark, introducing additional information about the palm, fingers and finger joints.

This allows Mosel to represent hand positioning independently of the primary arm structure.

### 4.2 Feet and Toes

The primary leg structure terminates at the foot landmark.

A detailed foot component can be attached to this structure, introducing additional information about foot positioning and toe articulation.

### 4.3 Face

A detailed facial component may introduce additional landmarks for representing facial orientation and features.

This component remains separate from the simplified head landmark.

## 5. Component Attachment and Integration

Detailed anatomical components will attach to corresponding landmarks within the primary skeletal structure.

Examples include:

| Primary landmark | Detailed component |
|---|---|
| Wrist | Hand and fingers |
| Foot | Detailed foot and toes |
| Head | Facial landmarks |

This arrangement allows Mosel to retrieve a complete-body pose before adding detailed anatomical components.

The image-generation model may initially infer complete anatomical structures from simplified landmarks. For example, it can generate a complete hand from the primary wrist endpoint, even when no explicit palm or finger landmarks are provided.

Explicit hand and finger landmarks can later provide more detailed guidance when required.

Similarly, the simplified torso structure provides skeletal positioning information without explicitly defining the chest's anatomical volume. The image-generation model is responsible for interpreting and filling in that volume.

## 6. Representation Diagrams

Proposed anatomical diagrams are included to illustrate:

- The primary complete-body skeletal structure.
- The central torso landmarks and their connections.
- The relationship between the primary skeleton and detailed anatomical components.
- The detailed hand and finger structure.

The current proposed skeletal diagram is maintained in the project repository:

`Docs/Architecture/Draft of Skeletal Pose.png`

These diagrams represent proposed structural designs and should not be treated as final validated anatomical specifications.

## 7. Design Considerations

The anatomical representation should follow these principles:

1. **Hierarchical detail:** Keep the primary skeleton simple while allowing additional anatomical detail through independent components.
2. **Reusability:** Detailed components should be reusable across different complete-body poses.
3. **Modularity:** Components should be independently retrievable and attachable to their corresponding primary landmarks.
4. **Extensibility:** The representation should allow additional landmarks and anatomical detail to be introduced as development progresses.
5. **Separation of responsibilities:** Mosel provides skeletal positioning information, while the image-generation model interprets and generates anatomical volume and appearance.
6. **Output compatibility:** The internal representation should remain independent of the output format required by individual image-generation systems.

The initial implementation will focus on the simplified 2D skeletal structure and its compatibility with OpenPose.

Further anatomical detail will be introduced incrementally as required by the project's development objectives.
