# Coordinate System

## 1. Purpose

This document defines how Mosel represents, stores and transforms skeletal coordinates.

The coordinate system provides a consistent method for representing joint positions independently of image resolution, while allowing retrieved poses to be adapted to different image dimensions and framing requirements.

The initial implementation will focus on 2D coordinates and compatibility with OpenPose.

## 2. Internal Coordinate Representation

Mosel will use a normalised Cartesian coordinate system with the origin positioned at the centre of the coordinate space.

The proposed coordinate range is:

- **X-axis:** -1 to +1
- **Y-axis:** -1 to +1

This provides a consistent coordinate system that does not depend on the dimensions or resolution of an output image.

Using a central origin also provides an intuitive reference for positioning and modifying skeletal landmarks.

## 3. Origin and Axis Convention

The coordinate system will follow these conventions:

- The origin `(0, 0)` represents the centre of the coordinate space.
- Positive X values move towards the right.
- Negative X values move towards the left.
- Positive Y values move upwards.
- Negative Y values move downwards.

This follows a conventional Cartesian coordinate system, making the representation easier to understand and modify.

### 3.1 Coordinate Reference

| Coordinate | Position |
|---|---|
| `(0, 0)` | Centre |
| `(-1, 0)` | Left boundary |
| `(+1, 0)` | Right boundary |
| `(0, +1)` | Upper boundary |
| `(0, -1)` | Lower boundary |

The coordinate system provides a shared reference for all skeletal landmarks.

## 4. Resolution Independence

Stored poses will not use image-specific pixel coordinates.

Instead, each skeletal landmark will be represented using normalised coordinates.

For example:

```json
{
  "joint": "left_wrist",
  "x": -0.35,
  "y": 0.42
}
```

This allows the same pose to be reused across different output resolutions without requiring separate library entries for each image dimension.

The original pose remains independent of the output canvas.

## 5. Output Canvas

Although stored poses are resolution-independent, Mosel will require the dimensions of the requested output image when generating OpenPose guidance.

The output canvas defines the boundaries within which the skeletal representation will be positioned.

Examples include:

- 512 × 512
- 768 × 1024
- 1024 × 1024

Canvas dimensions determine the available image space, while framing instructions determine how much of the character should occupy that space.

Image dimensions alone cannot determine the intended composition.

## 6. Framing and Shot Composition

Mosel will interpret the requested camera framing or shot type and use this information to adapt the retrieved pose.

Potential framing classifications include:

- Close-up
- Medium shot
- Full-body shot
- Long shot

These classifications influence the overall scale and positioning of the skeletal representation within the output canvas.

For example:

- **Close-up:** Enlarges and positions the pose so that only the intended upper portion of the character is visible.
- **Medium shot:** Positions the character to show an intermediate portion of the body.
- **Full-body shot:** Scales and positions the character so that the complete body fits within the canvas.
- **Long shot:** Positions the character smaller within the canvas, allowing more surrounding image space.

The same stored pose can therefore support different framing requirements without requiring additional pose-library entries.

## 7. Temporary Pose Transformation

Retrieved poses will be treated as reference templates.

Mosel should not directly modify the original coordinates stored in the pose library when adapting a pose to a particular image.

Instead, it will create a temporary working representation.

The process will involve:

1. Retrieve the original pose from the library.
2. Create a temporary copy of its skeletal coordinates.
3. Apply the required scale and positional adjustments based on the requested framing.
4. Transform the resulting coordinates into the output canvas coordinate space.
5. Pass the transformed representation to the appropriate output adapter.

This approach preserves the original pose while allowing the same template to be reused across different image dimensions and compositions.

## 8. Coordinate Transformation

Coordinate transformation converts Mosel's internal skeletal positions into positions suitable for the requested output canvas.

The process involves two related operations:

### 8.1 Framing Transformation

The temporary pose is scaled and repositioned to achieve the requested composition.

This transformation determines how large the character appears and where the character is positioned within the output image.

Scaling should preserve the relative proportions of the original skeletal structure.

The transformation should not independently stretch the horizontal and vertical axes in a way that distorts the pose.

### 8.2 Pixel Coordinate Conversion

After framing adjustments, the transformed coordinates are converted into image-space pixel positions.

For a centred coordinate system, the basic conversion can be expressed as:

**X pixel position:**

`pixel_x = (W / 2) + (x × S)`

**Y pixel position:**

`pixel_y = (H / 2) - (y × S)`

Where:

- `W` = output image width.
- `H` = output image height.
- `x` and `y` = transformed normalised coordinates.
- `S` = pixel scale applied to the normalised coordinate space.

The same scale factor is applied to both axes to preserve the proportions of the skeletal representation.

The scale and positional offsets will be determined by the framing transformation and output canvas requirements.

The resulting pixel positions can then be used to construct the skeletal representation required by the output system.

## 9. Canvas Clipping

When a pose is scaled and positioned for a particular framing, some skeletal landmarks may fall outside the output canvas.

This does not necessarily indicate an incorrectly constructed pose.

For example, a close-up composition may intentionally position the knees and feet beyond the visible image boundaries.

These landmarks can be excluded from the visible OpenPose output through canvas clipping.

Clipping should affect the generated output rather than modify or delete the original skeletal landmarks stored in the pose library.

The original pose remains available for subsequent transformations and reuse.

## 10. Separation of Coordinate Transformation and Output Adapters

Mosel's internal coordinate system should remain independent of individual output formats.

Coordinate transformation is responsible for adapting skeletal positions to the requested image composition and converting them into image-space coordinates.

Output adapters are responsible for translating Mosel's skeletal representation into formats supported by external systems.

For the initial implementation, an OpenPose adapter will handle the mapping of Mosel's anatomical landmarks to the corresponding OpenPose keypoints and the generation of OpenPose-compatible guidance.

Future output systems may require different landmark structures, coordinate conventions or rendering methods.

Keeping these responsibilities separate will allow additional output adapters to be developed without redesigning Mosel's internal coordinate system.

## 11. Design Considerations

The coordinate system should follow these principles:

1. **Resolution independence:** Stored poses should not depend on specific image dimensions.
2. **Central origin:** Use `(0, 0)` as the centre of the coordinate space.
3. **Consistency:** Maintain a consistent axis convention across all skeletal landmarks.
4. **Reusability:** Allow the same pose to support different resolutions and framing requirements.
5. **Non-destructive transformation:** Preserve original library entries when creating temporary transformed poses.
6. **Proportional scaling:** Maintain skeletal proportions when adapting poses to different image compositions.
7. **Modularity:** Keep internal coordinate processing independent of individual output adapters.
8. **Extensibility:** Allow the coordinate system to support future representations and output methods.

## 12. Design Status

The proposed coordinate convention uses a centre-origin normalised Cartesian coordinate system with values ranging from -1 to +1 on both axes.

The initial implementation will focus on 2D skeletal coordinates, temporary pose transformations, output canvas adaptation and conversion into OpenPose-compatible guidance.

The coordinate conventions and transformation methods will require validation through implementation and testing.

Future extensions may introduce additional coordinate representations where required by the project's development objectives.
