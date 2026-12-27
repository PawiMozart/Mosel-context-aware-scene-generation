# 03 — Coordinate System

## 1. Purpose

This document defines how Mosel represents pose positions, orientations, and framing in its internal 2D coordinate system.

The coordinate system must remain independent of output resolution and target format. Mosel Core stores and manipulates poses using canonical coordinates. Conversion into pixel coordinates is exclusively the responsibility of the selected output adapter.

## 2. Coordinate Space

Mosel uses a normalised Cartesian coordinate system.

- The origin `(0, 0)` is the centre of the coordinate space.
- Positive X points to the viewer's right.
- Negative X points to the viewer's left.
- Positive Y points upwards.
- Negative Y points downwards.
- Z is reserved for future use and ignored by the current 2D implementation.

The coordinate axes describe the viewer's image space, not the character's anatomical directions.

### 2.1 Anatomical Left and Right

Landmark names always follow the character's anatomy.

For a front-facing character, the character's left side appears on the viewer's right, and therefore normally has a positive X coordinate. The character's right side appears on the viewer's left and normally has a negative X coordinate.

This convention applies consistently to all bilateral landmarks, including shoulders, elbows, wrists, hips, knees, and ankles.

A character's facing direction does not change the meaning of landmark names.

## 3. Coordinate Values

### 3.1 Normalised Reference Space

The values `-1` and `+1` describe the reference coordinate space. They are not hard boundaries of the image or restrictions on valid landmark positions.

Coordinates outside this range are permitted. A landmark may be outside the visible canvas while retaining its original position in the pose.

For example, a landmark at `x = 1.2` is valid data. Whether it appears in the final output depends on framing and the target canvas.

### 3.2 Coordinate Precision

Coordinates use floating-point values. Mosel Core must retain sufficient precision during transformations and avoid unnecessary rounding.

Rounding and target-specific numeric conversion are handled by the output adapter when required.

## 4. Pose Placement and Standard Scale

### 4.1 Canonical Pose Origin

Stored poses use the tailbone landmark as their placement origin.

The tailbone must have a `KNOWN` position in every stored complete pose. A pose without a known tailbone position cannot be stored as a valid complete pose.

The tailbone is positioned at `(0, 0)` in the stored pose. All other landmark positions are represented relative to this origin.

### 4.2 Standard Standing Figure

The default human skeleton uses a standard standing reference height of `1.6` coordinate units, measured from the top-of-head extent to the bottom-of-foot extent.

This is a reference scale for consistent pose storage, not a restriction on character proportions. Character-specific proportions are handled through the skeleton definition and character constraints.

A pose may use a different overall scale when explicitly required, but stored poses must retain their canonical proportions.

### 4.3 Landmark Representation

Every landmark uses the following structure:

- `landmark`: Unique landmark identifier.
- `position`: X and Y coordinates, or `null` when coordinates are unavailable.
- `position_state`: `KNOWN` or `UNAVAILABLE`.
- `visibility_state`: `SHOWN` or `HIDDEN`.

Example:

```json
{
  "landmark": "left_wrist",
  "position": {
    "x": 0.35,
    "y": 0.15
  },
  "position_state": "KNOWN",
  "visibility_state": "SHOWN"
}
```

An unavailable position must use `null` coordinates:

```json
{
  "landmark": "left_wrist",
  "position": null,
  "position_state": "UNAVAILABLE",
  "visibility_state": "HIDDEN"
}
```

Position and visibility states are independent. A landmark can have known coordinates while hidden, or be shown while its position is unavailable.

A shown landmark with unavailable coordinates cannot be emitted as a valid positional output.

## 5. Orientation Representation

Position and orientation are separate properties. A landmark's position does not, by itself, define the direction a body part is facing.

Angular measurements use degrees. Positive angles rotate counter-clockwise in the coordinate space; negative angles rotate clockwise.

An unavailable orientation is represented by `null`. It must not be interpreted as zero degrees or as a default direction.

### 5.1 Character Facing Direction

`facing_direction` describes the character's overall facing direction relative to the viewer.

Allowed values:

- `FRONT` — the character faces the viewer.
- `BACK` — the character faces away from the viewer.
- `PROFILE_LEFT` — the character's anatomical left side is visible to the viewer.
- `PROFILE_RIGHT` — the character's anatomical right side is visible to the viewer.
- `THREE_QUARTER_FRONT_LEFT` — the character is partly turned, with the anatomical left side more visible.
- `THREE_QUARTER_FRONT_RIGHT` — the character is partly turned, with the anatomical right side more visible.
- `THREE_QUARTER_BACK_LEFT` — the character is partly turned away, with the anatomical left side more visible.
- `THREE_QUARTER_BACK_RIGHT` — the character is partly turned away, with the anatomical right side more visible.
- `null` — facing direction unavailable.

Left and right always refer to the character's anatomy, not the viewer's side.

These are categorical values rather than angular measurements.

### 5.2 Head Orientation

`head_orientation` describes the head's facing direction independently of the torso and relative to the viewer.

It uses the same directional values as `facing_direction`, including the front, back, profile, and three-quarter directions.

Head pitch is recorded separately:

- `head_pitch`: Angular measurement in degrees.
- `0°`: Looking straight ahead relative to the viewer's horizontal plane.
- Positive values: Looking upwards.
- Negative values: Looking downwards.
- `null`: Pitch unavailable.

The head's directional orientation and pitch are independent of torso facing. This allows the character to turn or tilt their head without changing the body's facing direction.

The 2D representation does not provide a complete 3D head orientation.

### 5.3 Hand Rotation

`hand_rotation` describes the hand's rotation relative to the forearm.

The reference direction is the vector from the wrist to the middle-finger knuckle.

- Unit: degrees.
- `0°`: The middle-finger direction continues along the forearm's direction.
- Positive values: Counter-clockwise rotation.
- Negative values: Clockwise rotation.
- `null`: Rotation unavailable.

Hand rotation is independent of palm-facing direction.

### 5.4 Palm-Facing Direction

`palm_facing` describes which way the palm faces relative to the viewer.

Allowed values:

- `TOWARD_VIEWER`
- `AWAY_FROM_VIEWER`
- `EDGE_ON`
- `null` — palm-facing direction unavailable.

This value is independent of hand rotation. It describes palm orientation rather than the direction in which the fingers point.

### 5.5 Foot Orientation

`foot_rotation` describes the foot's rotation relative to the lower leg.

The reference direction is the vector from the knee to the ankle.

- Unit: degrees.
- `0°`: The foot extends along the lower leg's direction.
- Positive values: Counter-clockwise rotation.
- Negative values: Clockwise rotation.
- `null`: Rotation unavailable.

The direction in which the foot faces relative to the viewer is stored separately as `foot_facing`.

Allowed values:

- `TOWARD_VIEWER`
- `AWAY_FROM_VIEWER`
- `EDGE_ON`
- `null` — facing direction unavailable.

This separates the foot's rotation relative to the leg from its depth-facing direction.

The 2D representation cannot fully express the three-dimensional orientation of the foot.

## 6. Framing

Framing determines how a stored pose is positioned and scaled within the target canvas.

Framing must preserve the pose's internal proportions and relationships. It must not modify the underlying stored pose.

### 6.1 Shot Types

The initial implementation supports four framing classifications:

- **Close-up:** Fits the head and upper torso, with the sternum as the lowest required primary landmark.
- **Medium shot:** Fits the head through the hips, with the tailbone as the lowest required primary landmark.
- **Three-quarter shot:** Fits the head through the knees, with the knees as the lowest required primary landmarks.
- **Full-body shot:** Fits the complete character, from the top-of-head extent to the bottom-of-foot extent, using the ankles as the lowest required primary landmarks.

The first release must support medium and full-body framing. Close-up and three-quarter framing are additional supported presets.

These classifications determine the region Mosel attempts to fit. They do not require landmarks outside the selected region to be deleted or modified.

### 6.2 Anatomical Extents and Padding

Framing bounds must account for anatomical extents beyond the primary landmarks.

The top-of-head extent and bottom-of-foot extent are derived from the skeleton definition's default proportions. They must not be independently estimated or configured for each framing operation.

A configurable margin is applied around the resulting framing bounds to prevent the character from sitting directly against the canvas edges.

This margin does not change the stored pose or skeleton proportions.

### 6.3 Framing Transformations

Framing may apply:

- Uniform scaling.
- Horizontal positioning.
- Vertical positioning.

Scaling must be uniform across both axes to preserve proportions. Non-uniform scaling must not be used to force a pose into a target aspect ratio.

Framing transformations apply to the pose as a whole, including applicable detail-set landmarks.

## 7. Canvas and Clipping

The target canvas defines the visible region into which the framed pose will be placed.

The coordinate system and stored pose are not restricted to the visible canvas. A landmark may remain outside the canvas after framing.

### 7.1 Clipping Behaviour

Clipping determines which portions of the pose fall outside the visible canvas.

Clipping must never change a landmark's:

- Position.
- `position_state`.
- `visibility_state`.

A landmark outside the canvas retains its original transformed position and recorded states. It must not be moved to the canvas edge or marked hidden merely because it is clipped.

### 7.2 Connections Across the Canvas Boundary

A connection whose two endpoints are both visible can be represented normally.

If one endpoint is outside the canvas, the connection remains part of the pose graph. Its visible portion may be clipped at the canvas boundary for output, but the original landmark positions and connection relationship must be preserved.

Clipping a connection must not create a new landmark or change the underlying graph.

## 8. Framed Coordinate Mapping

### 8.1 Framed Coordinate Space

After framing, the pose is represented in a canvas-relative coordinate space.

- The origin `(0, 0)` is the centre of the canvas.
- The shorter canvas dimension spans from `-1` to `+1`.
- The longer dimension extends proportionally according to the canvas aspect ratio.

This ensures that the same framed pose uses consistent proportions on square, portrait, and landscape canvases.

The longer dimension provides additional available space along its axis. It must not cause the pose to be stretched to fill that dimension.

### 8.2 Scale and Offset

The framed coordinates are calculated using:

\[
\text{framed} = S \times \text{stored} + \text{offset}
\]

Where:

- `stored` is the original canonical landmark coordinate.
- `S` is the uniform scale factor applied to both X and Y.
- `offset` is the translation applied to position the pose within the canvas.
- `framed` is the resulting canvas-relative coordinate.

The scale factor is selected using:

- The selected shot type.
- The target canvas dimensions.
- The extent of the relevant landmarks and anatomical bounds.
- The required margin.
- The pose's canonical scale.

The shorter canvas dimension is the limiting reference when determining how much of the pose can fit.

### 8.3 Position Offsets

`offset_x` and `offset_y` describe horizontal and vertical translation during framing.

Both offsets use framed coordinate units, with the canvas centre as their origin.

They position the pose within the available canvas region after scaling. They do not alter the relative positions of landmarks or the pose's internal proportions.

The scale and offsets are framing parameters. They are not pixel coordinates.

## 9. Relationship to Output Adapters

Mosel Core retains poses in canonical coordinates throughout retrieval, adjustment, validation, and framing.

The framed pose is then passed to the selected output adapter.

The adapter is responsible for:

- Receiving the target canvas dimensions.
- Converting canonical framed coordinates into the target format's coordinate system.
- Converting positions into pixel coordinates when required.
- Handling target-format-specific landmark requirements.
- Applying the target format's supported orientation and visibility conventions.
- Reporting information that cannot be represented by the target format.

The adapter must not silently invent missing landmark positions or orientations.

If conversion fails, the adapter must report an error and stop conversion.

Pixel-coordinate conversion does not belong to Mosel Core or this coordinate-system specification. It is defined by the individual adapter.

## 10. Implementation Principles

The following rules apply throughout the coordinate system implementation:

1. Stored poses use canonical coordinates, independent of image resolution.
2. The tailbone is the required canonical placement origin for complete stored poses.
3. X and Y describe viewer-space directions; landmark names follow character anatomy.
4. Z is reserved and ignored by the current 2D implementation.
5. Coordinates outside the reference range are valid.
6. Position, visibility, and orientation are separate properties.
7. Unknown positions and orientations must be represented explicitly, not inferred from default values.
8. Framing applies uniform scaling and translation without changing the pose's internal proportions.
9. Anatomical extents derive from skeleton proportions; framing margin is configurable.
10. Clipping never changes stored landmark positions or visibility states.
11. Pixel conversion is exclusively the responsibility of the selected output adapter.
