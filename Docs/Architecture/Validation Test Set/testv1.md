# Pose Retrieval Evaluation Criteria — v1.0

## 1. Purpose

This document defines the scope, methodology and evaluation criteria for testing Mosel's initial pose retrieval capability.

The primary objective is to determine whether Mosel can retrieve an appropriate existing complete pose from a pose library based on a natural-language description.

This evaluation is limited to retrieval. It does not assess pose construction, adjustment or the generation of an exact skeletal configuration.

## 2. Evaluation Scope

### 2.1 Included functionality

Mosel must be capable of:

- Searching the available pose library using a natural-language description.
- Retrieving complete poses only.
- Selecting the single most relevant complete pose.
- Returning a relevance score between 0% and 100%.
- Identifying requested characteristics that the retrieved pose does not satisfy.
- Returning the closest available match, even when no particularly suitable pose exists.

### 2.2 Excluded functionality

The following capabilities are outside the scope of this evaluation:

- Individual body part retrieval.
- Individual limb or joint retrieval.
- Pose component retrieval.
- Combining multiple poses.
- Adjusting the retrieved pose.
- Constructing a new pose.
- Compensatory anatomical movement.
- Multi-subject pose retrieval.

These capabilities may be evaluated separately as Mosel develops.

## 3. Retrieval Philosophy

The retrieval system is responsible for selecting a suitable starting pose. The adjustment system will subsequently be responsible for modifying that pose to better satisfy the user's description.

Retrieval should therefore prioritise the general pose category and overall body configuration rather than requiring an exact match for every joint.

For example, if the user requests a person running with their right arm raised, retrieving an existing running pose may constitute successful retrieval even if the arm position differs.

The retrieved pose should remain unchanged throughout this evaluation.

## 4. Test Pose Library

The initial evaluation will use 20 complete poses representing a variety of body configurations and actions.

The library should prioritise meaningful differences between poses rather than multiple minor variations of the same pose.

| ID | Pose category |
|---|---|
| 01 | Standing |
| 02 | Sitting on a chair |
| 03 | Sitting cross-legged |
| 04 | Kneeling |
| 05 | Squatting |
| 06 | Lying on the back |
| 07 | Lying on the stomach |
| 08 | Walking |
| 09 | Standing side stretch |
| 10 | Standing leaning-forward bend |
| 11 | Running |
| 12 | Jumping |
| 13 | Waving |
| 14 | Reaching |
| 15 | Lunging |
| 16 | Lying on one side |
| 17 | Bridge |
| 18 | All fours |
| 19 | Wide stance |
| 20 | One-legged pose |

This list defines the initial evaluation library only. It does not define the complete range of poses that Mosel may eventually support.

Each category must have a predefined complete pose available for retrieval.

## 5. Test Prompt Design

### 5.1 Primary retrieval tests

Primary test prompts will describe poses represented within the evaluation library.

Each prompt must have a predetermined expected pose category before testing begins.

Prompts should use natural language rather than relying exclusively on the exact name or tags assigned to a pose.

For example:

- A person sitting with their legs crossed.
- A person sitting cross-legged on the floor.

Both descriptions should identify the sitting cross-legged category.

Where appropriate, multiple descriptions may be used to evaluate whether Mosel recognises different ways of expressing the same pose.

### 5.2 Supplementary retrieval tests

A smaller number of supplementary prompts will describe poses that are not directly represented in the evaluation library.

These tests will evaluate whether Mosel:

- Returns the closest available complete pose.
- Reports an appropriate relevance score.
- Identifies characteristics that are not satisfied by the retrieved pose.
- Avoids inventing or modifying a pose.

Supplementary results must be reported separately from primary retrieval accuracy.

## 6. Evaluation Criteria

### 6.1 Primary retrieval outcome

Each primary retrieval test receives one of two outcomes.

| Outcome | Score | Criteria |
|---|---:|---|
| Achieved | 1 | Mosel retrieves the expected general pose category. |
| Incorrect | 0 | Mosel retrieves a different general pose category. |

No partial points will be awarded for primary retrieval accuracy.

### 6.2 General pose category

A retrieved pose is considered achieved when it belongs to the expected general pose category.

Differences in finer details do not automatically make retrieval incorrect.

These may include:

- Individual limb positioning.
- Head orientation.
- Hand gestures.
- Minor differences in torso orientation.
- Other details intended to be handled by the adjustment system.

For example, retrieving a running pose for a running prompt is achieved even if the precise arm position differs from the description.

However, retrieving a walking pose for a running prompt is incorrect because walking and running are separate categories in the initial test library.

### 6.3 Relevance score

Mosel must return a relevance percentage between 0% and 100% for its selected pose.

The relevance score represents how closely the retrieved pose matches the description.

The score is separate from the binary retrieval outcome.

A pose may therefore achieve the correct general category while receiving less than 100% relevance because some requested details are not satisfied.

A high relevance score does not override an incorrect retrieval outcome.

The evaluation should record whether relevance scores meaningfully reflect the quality of the match.

### 6.4 Unmatched requirements

Mosel should identify requested characteristics that are not satisfied by the retrieved pose.

These may include differences in limb position, orientation or other pose details.

Unmatched requirements are recorded for analysis but do not automatically cause a primary retrieval test to fail.

## 7. Retrieval Accuracy

Primary retrieval accuracy is calculated using:

\[
\text{Retrieval Accuracy} =
\frac{\text{Achieved Tests}}{\text{Total Primary Tests}}
\times 100
\]

For example, if Mosel achieves 18 of 20 primary tests:

\[
\frac{18}{20}\times100=90\%
\]

Where multiple prompts are used for a single pose category, each prompt constitutes an individual retrieval test.

Results should also be recorded by pose category to identify categories that Mosel consistently struggles to retrieve.

## 8. Supplementary Evaluation Metrics

The following information should be recorded separately from primary retrieval accuracy:

- Average relevance score.
- Relevance scores for achieved retrievals.
- Relevance scores for incorrect retrievals.
- Unmatched requirements.
- Incorrectly inferred or invented requirements.
- Retrieval behaviour when the requested pose is absent from the library.

These metrics are intended to support debugging and future improvements without introducing partial credit into the primary retrieval outcome.

## 9. Test Recording

Each test should record:

| Field | Description |
|---|---|
| Test ID | Unique identifier for the test. |
| Prompt | Original natural-language description. |
| Expected category | Predetermined correct category for primary tests. |
| Retrieved pose | Pose selected by Mosel. |
| Relevance score | Percentage returned by Mosel. |
| Outcome | Achieved or Incorrect for primary tests. |
| Unmatched requirements | Requested characteristics not satisfied. |
| Notes | Unexpected behaviour or observations. |

Supplementary tests must be identified as such and evaluated against their closest available match rather than included in primary accuracy.

## 10. Repeatability and Regression Testing

The evaluation library and test prompts should be versioned and retained within the project repository.

Where applicable, each test run should record:

- Mosel version.
- Pose library version.
- Language model version.
- Retrieval configuration.
- Relevant inference settings.
- Evaluation criteria version.

The same tests should be rerun following changes to the retrieval system.

Previous results should be retained to allow comparison between versions and identify regressions.

## 11. Future Development

The initial evaluation deliberately limits the complexity of retrieval.

Future test sets may introduce:

- Multiple similar poses within the same category.
- Larger pose libraries.
- Pose component retrieval.
- More complex natural-language descriptions.
- Ambiguous descriptions.
- Negation and exclusion requirements.
- Multiple subjects.
- Pose adjustment and construction.

These capabilities should be evaluated separately where practical so that failures can be attributed to the appropriate subsystem.

The initial 20-pose evaluation should remain available as a regression test as Mosel develops.

## 12. Evaluation Criteria Versioning

This document establishes Pose Retrieval Evaluation Criteria v1.0.

If testing reveals shortcomings in the evaluation methodology, the criteria may be revised.

Previous criteria and results should be preserved. Where appropriate, earlier test results may be reassessed against the revised criteria, with the criteria version clearly identified.

Changes to evaluation criteria should not silently alter historical results.
