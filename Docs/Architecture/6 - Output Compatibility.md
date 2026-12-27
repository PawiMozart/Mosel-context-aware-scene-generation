# 06 - Output Compatibility

## 1. Purpose

This document defines how Mosel converts its internal anatomical representation into external output formats.

Mosel uses a canonical, output-independent anatomical representation. Output adapters are responsible for translating this representation into their respective target formats.

The adapter system is designed to be modular, independently distributable and extensible, allowing Mosel to support additional output formats without changing its internal representation.

## 2. Adapter Architecture

### 2.1 One-to-One Adapter Design

Each adapter is responsible for exactly one target output format.

For example:

- OpenPose Adapter → OpenPose output.
- Future output formats → Separate dedicated adapters.

A different adapter must be used when a different output format is required.

This approach keeps conversion logic isolated, simplifies debugging and allows adapters to be developed, updated and maintained independently.

### 2.2 Canonical Representation

All adapters receive the same canonical Mosel anatomical representation.

Mosel Core does not maintain separate internal representations for individual output formats. Instead, each adapter performs its own conversion from the canonical representation into its designated target format.

This ensures that:

- Mosel's internal representation remains independent of external formats.
- New adapters do not require changes to Mosel Core simply to support another output format.
- All adapters operate from a consistent source of anatomical information.
- The original Mosel representation remains unchanged during conversion.

## 3. Conversion Responsibilities

Each adapter is responsible for translating the canonical Mosel representation into its designated output format.

The conversion process includes:

1. Receiving the canonical Mosel representation.
2. Checking whether the incoming representation is compatible.
3. Validating the information required for conversion.
4. Mapping supported anatomical landmarks and attributes.
5. Converting coordinates and other required values into the target format's conventions.
6. Generating the target output.
7. Producing a conversion report.

Adapters must not silently misrepresent anatomical information or produce output that falsely implies unsupported information was successfully converted.

## 4. Unsupported Information

Not every output format can represent all the information available in Mosel's canonical representation.

For example, Mosel may contain detailed finger landmarks, while a particular OpenPose representation may only support wrist positions.

### 4.1 Information Disclosure

Every adapter must disclose which information it cannot represent in its target format.

This includes information that is:

- Omitted entirely.
- Simplified during conversion.
- Approximated using available target-format information.

This requirement applies to official adapters, community-developed adapters and forks.

Developers must update their documentation whenever changes to an adapter affect its conversion capabilities.

### 4.2 Handling Unsupported Information

Adapters should convert all supported information while clearly reporting information that cannot be represented.

Known limitations do not automatically constitute conversion failures.

A configuration option may allow users to control how unsupported-information warnings are handled. However, this must not result in information being silently misrepresented or falsely reported as converted.

The original canonical Mosel representation must remain unchanged.

## 5. Validation and Error Handling

Validation is a mandatory part of the conversion process.

Rather than introducing subjective validation levels, each adapter performs the technical checks necessary to ensure that conversion can be completed correctly.

### 5.1 Input Validation

Checks whether the incoming Mosel representation has a valid structure and contains information that can be interpreted by the adapter.

### 5.2 Conversion Validation

Checks whether the adapter can correctly map the available information into its designated output format.

Known limitations, such as unsupported landmarks, must be distinguished from unexpected conversion problems.

### 5.3 Output Validation

Checks whether the generated output conforms to the requirements of its target format.

### 5.4 Conversion Failures

If an adapter encounters a conversion failure, it must:

- Stop the conversion process.
- Avoid producing invalid or misleading output.
- Generate a descriptive error.
- Record the error in the ComfyUI log.
- Return the failure status through its reporting interface.

Adapters must not silently continue when a conversion cannot be completed correctly.

## 6. Conversion Reporting

Every adapter must provide a structured report describing the result of its conversion.

The reporting interface consists of:

| Component | Responsibility |
|---|---|
| Output | The converted data or image, when successfully generated. |
| Status | Indicates successful, partial or failed conversion. |
| Conversion Report | Describes converted, omitted, simplified and approximated information. |
| Error Details | Provides a descriptive explanation when conversion fails. |

The report allows users and developers to identify conversion limitations and diagnose problems without having to inspect the generated output manually.

Errors must also be recorded in the ComfyUI log.

## 7. Adapter Compatibility

Adapters must declare their compatibility requirements so Mosel can determine whether they can operate with the installed system.

Each adapter must identify:

- Its own adapter version.
- The Mosel schema versions it supports.
- Its designated target output format.
- The target format version it supports, where applicable.

### 7.1 Compatibility Checking

Mosel checks the adapter's declared compatibility against the installed Mosel system and the incoming canonical representation.

If the adapter is compatible, loading and conversion may proceed.

If a compatibility mismatch is detected, the adapter must not be loaded or used for conversion.

### 7.2 Compatibility Errors

A compatibility mismatch must raise a descriptive error explaining the issue.

Where applicable, the error should identify:

- The adapter involved.
- The detected incompatibility.
- The required and detected schema versions.
- The corrective action required, such as installing a compatible adapter version.

The failure of one adapter should not prevent the rest of Mosel from operating with other compatible adapters.

## 8. Adapter Distribution and Installation

Adapters are independently distributed components.

Users are responsible for obtaining and installing additional adapters that are not included in the official Mosel distribution.

### 8.1 Official Distribution

The original Mosel distribution will include all components required for its intended initial functionality, including its default output adapter.

A fresh installation should therefore work without requiring users to find and install additional components.

### 8.2 Community Adapters

Community developers may independently create and distribute adapters for additional output formats.

Users who want to use these adapters must:

1. Obtain the adapter from its distributor or repository.
2. Download it manually.
3. Install it in the designated Mosel adapter directory.
4. Load it through ComfyUI.

Mosel will not automatically download or install community adapters.

### 8.3 Updates

Adapters are updated independently of Mosel Core.

Users are responsible for manually obtaining and installing adapter updates.

This approach avoids requiring a central adapter marketplace or automated download service in the initial implementation.

## 9. Adapter Configuration

Adapters may expose configuration options that control their conversion behaviour and target output settings.

Configuration must not alter Mosel's original canonical representation.

### 9.1 Shared Configuration

Where applicable, adapters should provide a consistent set of shared configuration options, including:

- Handling of unsupported information.
- Conversion and error-reporting behaviour.
- Target output settings.

### 9.2 Adapter-Specific Configuration

Each adapter may expose additional settings relevant to its designated output format.

For example, an OpenPose adapter may provide:

- Output resolution.
- Image format.
- Skeleton layout.
- Rendering options.
- Coordinate conversion settings.

These options will vary depending on the target format.

### 9.3 User Interface

Configuration options should be presented through dropdown or expandable settings sections.

Basic functionality should use sensible default settings so that new users are not required to configure advanced options before using an adapter.

Advanced settings should remain accessible to users who require additional control.

## 10. Design Principles

The adapter architecture follows these principles:

1. **Single responsibility:** Each adapter supports one designated output target.
2. **Canonical compatibility:** Every adapter receives the same Mosel anatomical representation.
3. **Independent conversion:** Conversion logic belongs to the adapter, not Mosel Core.
4. **Information transparency:** Unsupported, omitted, simplified and approximated information must be disclosed.
5. **Conversion integrity:** Failed conversions must generate errors rather than silently producing invalid output.
6. **Compatibility checking:** Adapters must declare their supported Mosel schema versions.
7. **Independent distribution:** Adapters can be developed, distributed and updated separately.
8. **User control:** Users manually manage additional adapters and can configure their behaviour.
9. **Extensibility:** New output formats should be supportable without redesigning Mosel's internal anatomical representation.

## 11. Implementation Scope

The initial implementation will focus on the OpenPose adapter.

The first adapter will establish the conversion interface, compatibility checks, validation requirements and reporting structure that future adapters can follow.

Additional output formats and community adapters can be developed independently once the initial architecture is established.

Specific ComfyUI node arrangements, adapter loading mechanisms, directory structures and implementation details will be defined in the Software Architecture document.
