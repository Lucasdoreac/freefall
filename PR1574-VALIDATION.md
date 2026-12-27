# Siri voice settings candidate validation

Moves Siri discovery out of Settings rendering, uses the asynchronously loaded catalog, bounds the helper wait, and includes pronunciation substitutions plus focused Swift tests.

## Evidence
- Run `python3 scripts/pr1574_settings_probe.py` for a source-level comparison of the blocking path and bounded wait.
- Candidate result: PASS. This does not measure app responsiveness or Siri playback.
- Repository CI for this candidate: pending.

## Remaining validation
Check voice selection and pronunciation editing in macOS Settings. Then generate a neutral phrase through app TTS and confirm playback and prior-speaker stop. Source checks and fixtures are not proof of audible behavior.
