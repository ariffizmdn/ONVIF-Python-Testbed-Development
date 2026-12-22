# Development checklist

## Foundation

- [ ] 1. Open this folder in VS Code. Check Python and Git versions. Create a project virtual environment and select its interpreter. Verify Python runs from it.
  - [x] Check Python and Git versions and verify the project virtual environment.
  - [ ] Open the folder in VS Code and confirm the selected interpreter.
- [x] 2. Add the Python package and test directory. Add project metadata and pytest as a development dependency. Verify a first small test passes.
- [ ] 3. Complete Git setup and publish the initial commit.
  - [x] Initialise the local repository on `main`.
  - [ ] Configure the commit author, inspect project files and make the first commit.
  - [ ] Connect the empty GitHub repository chosen by the owner and push. Verify the branch appears on GitHub.

## Checkpoint A

- [x] The project virtual environment can run the tests.
- [x] Reviewed the files listed by Git in the project repository.

## Offline session

- [ ] 4. Define the event and session record fields. Test required fields and timestamp units. Depends on 2.
- [ ] 5. Generate deterministic synthetic events and save them to SQLite. Read them back and compare counts. Depends on 4.
- [ ] 6. Add session start and stop plus a synthetic audio/video input. Record input mode and failures. Depends on 5.

## Checkpoint B

- [ ] Run an offline session twice and inspect the resulting records.
- [ ] Verify missing events and invalid inputs are reported.

## Integration and evaluation

- [ ] 7. Confirm the actual hardware model, available interfaces and required scope with the supervisor. Record limitations. Depends on 1.
  - [x] User confirmed CV prototype, audio-angle estimation and sound-to-PTZ integration are required.
  - [ ] Record actual equipment and align thesis scope with the confirmed proposal milestones.
  - [ ] Confirm dashboard, speaker output, static-camera input and playback requirements.
- [ ] 8. Define camera and media adapter boundaries and test them with simulated responses. Depends on 6.
- [ ] 9. Collect a small real-data pilot as soon as inputs are available. Record session metadata, reference events, channel timing, ground-truth angles and failures. Obtain recording permission. Depends on 4 and 7.
- [ ] 10. Implement metric calculations using known synthetic records. Verify expected values and edge cases. Depends on 5.
- [ ] 11. Evaluate a pretrained CV baseline on separately labelled real clips. Record model version, settings, accuracy and runtime. Depends on 9 and 10.
- [ ] 12. Evaluate audio-angle estimates against independently recorded reference angles. Record channel limitations and invalid estimates. Depends on 9 and 10.
- [ ] 13. Integrate sound-to-PTZ behaviour with a simulator first. Record proposed actions and outcomes. Evaluate physical trials when available. Depends on 8, 11 and 12.
- [ ] 14. Run documented scenarios and preserve measurements, conditions and limitations. Compare live results with real-recording replay and label simulation separately. Depends on 10–13.
- [ ] 15. Add the dashboard and remaining scoped inputs or outputs. Depends on 6 and scope confirmation.

## Checkpoint C

- [ ] Tests pass and saved sessions can be inspected.
- [ ] Live, recorded and simulated results are clearly labelled.
- [ ] Each attempted physical trial has a result or a documented reason for missing evidence.
- [ ] Evaluation includes CV, audio-angle and integrated outcomes, with reference measurements and limitations.
- [ ] Chapter 4 reports only work and measurements actually completed.

## Documentation

- [ ] 16. Write setup and usage instructions, architecture and test procedures.
- [ ] 17. Review objectives against evidence and record limitations and future work.
