# Project Outline (from Notion)

## One-paragraph summary

Build a daily automation that selects a Psalm verse, converts it to speech with ElevenLabs, sends the audio via Signal, and cleans temporary artifacts. The MVP should prioritize reliability, observability, and secure key handling, then expand with personalization and richer features.

## Architecture

1. Select daily Psalm verse (random or sequential)
2. Convert verse text to audio (ElevenLabs)
3. Save audio file temporarily
4. Send audio to Signal recipient(s)
5. Clean up temporary file(s)

## Components

- OpenClaw agent/workflow orchestration
- ElevenLabs API
- Signal CLI
- Cron scheduler

## Success Targets

- Delivery reliability: >= 99% over 30 days
- Schedule consistency: within +/-10 minutes on >= 95% of days
- Actionable logs for every failed run
- No API keys committed to git
- Temp file cleanup on all paths (success/failure)

## Immediate Next Steps

1. Decide verse strategy (random or sequential)
2. Configure secrets in env
3. Implement modular MVP pipeline
4. Add logs + retries + timeouts
5. Test manually with one recipient
6. Enable cron and monitor first runs
