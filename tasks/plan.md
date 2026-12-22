# Implementation plan

Sources: Thesis/Draft Thesis.docx, Chapters 1 and 3, and the proposal document, presentation and three diagrams in Proposal, reviewed on 22 December 2026. Chapter 2 supplies context. Chapter 4 is currently a set of headings.

## Goal

Build a modular Python research testbed with a CV prototype, audio-angle estimation and sound-to-PTZ integration. The user has confirmed these are required. Prioritise collecting real measurements and evaluating the system, including unsuccessful runs. Start with synthetic inputs to verify the logging path, then collect physical data as early as practical. Distinguish live, recorded and simulated observations. Report actual results only after running the tests.

## Scope and assumptions

- The thesis proposes camera control, video acquisition, audio input, structured logging and evaluation. The dashboard, speaker output and static-camera input are also mentioned in the objectives or proposal. Confirm their required depth with the supervisor before treating them as completed features.
- The user has confirmed that the proposal's CV prototype, audio-angle estimation and sound-to-PTZ integration are required. Update the thesis scope and objectives to reflect that decision.
- The thesis does not select a model or training dataset. A proposed starting baseline is pretrained YOLOv8n object detection via Ultralytics, reflecting the proposal's literature examples. Check class coverage, performance on the actual computer and licence terms before adopting it. Begin with inference on authorised recordings. Training is only needed if the baseline fails the defined task and labelled data are available.
- Treat physical performance as an open research result. A failed physical run is evidence when the conditions, expected outcome, observations and limitations are recorded. Replay of real recordings is distinct from a live hardware result.
- Start on Windows with Python, VS Code and Git. Use a project virtual environment. Python 3.12 is a proposed starting version, subject to compatibility checks with chosen libraries.
- Keep original media and thesis files outside the code repository. Use synthetic fixtures for examples.
- Hardware model and capabilities remain unverified. The draft's E1 5 MP PoE description needs checking against the actual model. The E1 family includes models with different capabilities. The proposed two-microphone arrangement also needs verification.

## Architecture

Suggested modules in a future src package named testbed:

| Module | Responsibility |
| --- | --- |
| models | Session IDs, source IDs, event records, timestamps and outcomes |
| clock | Wall-clock timestamps and monotonic elapsed time |
| sources | Common input interface and synthetic or recorded sources |
| camera | Boundary for the planned camera adapter and a simulator |
| logging | SQLite event persistence and references to media files |
| session | Start, stop and coordinate sources and logging |
| evaluation | Calculate metrics from saved session evidence |
| vision | Record detections and inference timing for the chosen baseline |
| audio_angle | Estimate angle from time-aligned microphone observations and report validity |
| fusion | Record how audio and visual observations inform the proposed camera action |
| cli | Run a repeatable session from a configuration |
| dashboard | Optional local display once the core flow works |

Use a small command-line entry point first. Keep live device details behind an adapter boundary. Choose library versions only after checking compatibility. The thesis names OpenCV, PyAV and onvif-zeep as candidates. Python's sqlite3 and time modules cover basic logging and clocks.

## Data contract

Each event should have a session ID, event ID, source ID, event type, host UTC timestamp, outcome and optional media reference. Store a source timestamp and clock identifier when available. Use monotonic time for durations. Record the input mode and units. A host arrival timestamp alone does not establish sensor synchronisation.

## Milestones

1. Create the repository skeleton and verify a fresh Python environment. Define the experiment manifest and event records.
2. Generate synthetic events and persist them to SQLite. Read them back and compare counts. Verify failure records.
3. Check actual hardware availability and collect a small consented pilot recording with reference observations. Preserve raw timing and channel metadata. Continue with recorded data when live integration is unavailable.
4. Evaluate a pretrained CV baseline on labelled, held-out real clips. Record model version, settings, detections and inference time.
5. Evaluate audio-angle estimates against known reference angles using actual multichannel recordings. Check channel timing and geometry limitations. Report invalid estimates.
6. Integrate the confirmed sound-to-PTZ feature through a simulated camera boundary first, then evaluate the available physical system. Record proposed actions, acknowledgements, observed outcomes and failures separately.
7. Run repeatable evaluation scenarios, export results and compare physical runs with replay. Add the dashboard and document installation and results.

## Evaluation

| Measure | Definition |
| --- | --- |
| Command response | Elapsed monotonic time from dispatch to protocol response |
| Movement completion | Separately observed time to the declared completion condition |
| Preset repeatability | Spread of observed positions relative to a documented baseline |
| Acquisition reliability | Successful starts divided by attempted starts, with duration and errors |
| Frame loss | Missing expected frames divided by expected frames when the expected count is reliable |
| Timestamp alignment | Offset and change in offset against a defined common event |
| Log completeness | Expected events matched to stored records divided by expected events |
| System response | Elapsed time between explicitly defined start and end events |
| CV detection | Precision, recall and mAP against held-out annotations, with the matching rule documented |
| CV runtime | Inference time per frame and end-to-end processing time, with hardware and frame size recorded |
| Audio angle | Absolute angular error against independently recorded reference angles, with circular wraparound handled |
| Integrated outcome | Successful trials divided by attempted trials, plus time to the declared outcome and failure categories |

Record trial counts, units, conditions, clock sources and failures. Choose thresholds before collecting results. Mark measurements unavailable when the device or evidence does not support them.

## Real-data collection and evidence

1. Define a pilot session ID, date, input mode, device and software versions, scenario, trial number and reference observation. Obtain permission for recordings and avoid collecting identifiable people where possible.
2. Preserve original video and separate audio channels when available, their time bases, sample rate, channel order and any observed gaps. Record which timestamps are host arrival times and which originate at the source.
3. Record a known reference event for timing and an independently measured sound angle for each angle trial. Document how the reference was established and its uncertainty.
4. Annotate the relevant object boxes and event times in a small set of real clips. Separate development and evaluation clips by session to reduce leakage. Record annotation rules.
5. Save outcomes for every attempt, including failures, missing frames, invalid angles and unavailable hardware. Keep live, replay and synthetic runs labelled separately.
6. Preserve a session manifest, raw-file references, derived metrics and analysis version. Keep recordings outside the public repository and share only material with permission.

## Failure and fallback

If the physical system fails, retain the failure evidence and collect any independently available real inputs. Replay those recordings to evaluate the CV or audio modules. Use simulation for software checks only. Report unmeasurable physical outcomes as unavailable, explain why and state what further evidence is needed.

## Risks and decisions

- Hardware availability may delay live tests. Collect real inputs independently where possible, and use labelled simulated inputs for software checks.
- Source clocks may differ. Retain original timing metadata and report measured offsets.
- Large recordings can bloat the repository. Keep raw sessions outside Git.
- The confirmed scope includes CV, audio-angle estimation and sound-to-PTZ integration. Record the difference from the draft and update the thesis accordingly.
- A dashboard may consume time before the core works. Build the session and logging path first.

## Proposal cross-check

- The methodology flowchart develops and checks hardware and software separately before integration and evaluation.
- The WBS includes multi-microphone channels, speaker interface, recorded and simulated inputs, logging and playback, and functional tests. Confirm the required depth of the remaining interfaces.
- The proposal test table adds an audio-angle error measure using known angles. Angle estimation is confirmed in scope, so prepare independent reference measurements.
- The presentation expects a dashboard and benchmarking. Record the implemented dashboard scope and distinguish measured comparisons from observations based on product documentation.
- The presentation and flowchart describe frame-accurate synchronisation. Treat that as a target requiring measured evidence, not an established result.

## References for setup

- VS Code Python tutorial: https://code.visualstudio.com/docs/python/python-tutorial
- Python virtual environments: https://docs.python.org/3/library/venv.html
- pytest: https://docs.pytest.org/en/stable/getting-started.html
- GitHub initial import: https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github
