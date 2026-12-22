# Evaluation protocol

This is a proposed protocol. Trial counts are planning targets and must be recorded as actual counts after each run. No results have been collected in this repository.

## Evidence types

| Mode | Evidence it can support |
| --- | --- |
| Live physical | Measured device behaviour, physical response and end-to-end timing when observable |
| Replay of real recordings | CV and audio processing performance on recorded data under the replay conditions |
| Synthetic | Software correctness, edge cases and repeatable regression tests |

Keep these results separate. Replay cannot establish live motor latency. Synthetic data cannot establish real-world detection or angle accuracy.

## Pilot collection

1. Obtain permission to record the chosen area and participants. Prefer controlled, non-identifying scenes and benign sound sources. Keep raw recordings outside the public repository.
2. Assign a session ID and trial ID. Record date, equipment, software and model versions, scene conditions, input mode, sample rates, image size, channel ordering and clock sources.
3. Capture video and separate audio channels where available. Preserve original timing metadata and note missing samples or frames. Record a visible and audible reference event where practical and document its timing uncertainty.
4. Record independently measured source angles and their uncertainty for audio trials. Note microphone spacing and orientation. A two-microphone pair can have directional ambiguities. Mark ambiguous estimates as such.
5. Label relevant objects and event times in selected real clips. Split development and evaluation clips by session. Document annotation rules and disagreements.
6. Record every attempted trial, including unsuccessful or unavailable observations. Preserve the reason for missing measurements.

## Suggested trial matrix

| Trial group | Proposed pilot | Record |
| --- | --- | --- |
| CV baseline | Several clips with varied lighting and viewpoints | Reference boxes, detections, confidence, processing time |
| Audio angle | Repeated observations at several measured angles | Reference angle, estimate, validity, noise conditions |
| Integrated behaviour | Repeated controlled events with known reference outcomes | Event time, estimated angle, proposed action, response and observed outcome |
| Timing and logging | Repeated sessions with a reference event | Clock sources, offsets, expected and stored events |
| Reliability | Normal runs and documented interruptions | Attempts, successes, missing data and failure reasons |

Set the final trial count and acceptance criteria before the main evaluation. Report the actual count and any exclusions.

## Measures

- CV precision and recall use documented matching rules and labelled evaluation clips. Report mAP if enough annotations exist. Record inference time and hardware.
- Audio angular error is the smallest circular difference between the estimated and reference angles. Report median or mean error, valid-trial count and ambiguous or invalid estimates.
- Integrated success rate is successful trials divided by attempted trials. Define success before running trials. Record the time from the reference event to the observed outcome when measurable.
- Command response time runs from dispatch to protocol response. Physical movement completion requires a separate observation.
- Timestamp alignment uses the observed offset at a reference event and its change over time. Host arrival times alone do not establish capture synchronisation.
- Log completeness is matched expected events divided by expected events. Report duplicates and incomplete records separately.
- Frame loss uses missing expected frames divided by expected frames only when the expected count is reliable.

## When hardware fails

Retain the session manifest, observed symptoms, attempted trials and available recordings. Collect real video or audio independently where possible and evaluate each module on those recordings. Use synthetic inputs to verify software paths. Mark unavailable physical metrics as unavailable and explain the evidence gap.

## Deliverables for Chapter 4

- Equipment and software inventory
- Session manifests and recording references
- Annotation and reference-measurement method
- Per-trial results, including failures
- Summaries separated by input mode
- Limitations, uncertainty and deviations from the proposal
