# MVP Checklist — Daily Psalm Voice Delivery

## Phase 0 — Setup

- [ ] Confirm target sender account/number for Signal
- [ ] Confirm first recipient list (start with 1)
- [ ] Decide verse mode: random or sequential
- [ ] Create `.env` from `.env.example`
- [ ] Verify `signal-cli` works from shell
- [ ] Verify ElevenLabs API key validity

## Phase 1 — Core Pipeline

- [ ] Implement verse selection (`src/psalm_source.py`)
- [ ] Implement ElevenLabs TTS (`src/tts_elevenlabs.py`)
- [ ] Implement Signal delivery wrapper (`src/signal_delivery.py`)
- [ ] Implement orchestration entrypoint (`src/daily_psalm.py`)
- [ ] Ensure temp audio cleanup on success/failure

## Phase 2 — Reliability + Observability

- [ ] Structured logging to stdout + `logs/`
- [ ] Retry strategy for transient API/network failures
- [ ] Hard timeouts for API calls and signal send
- [ ] Non-zero exit codes on failed runs
- [ ] Add run summary line (success/failure, latency)

## Phase 3 — Ops + Scheduling

- [ ] Manual dry run (no send) passes
- [ ] Manual live run sends to test recipient
- [ ] Configure cron (`cron/daily_psalm.cron`)
- [ ] Validate first two scheduled runs
- [ ] Add lightweight health/runbook docs

## Stretch (post-MVP)

- [ ] Add verse text alongside audio delivery
- [ ] Add recipient groups
- [ ] Add preference profiles (themes/books)
- [ ] Add commentary/devotional mode
- [ ] Add simple web status/config UI
