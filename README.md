# eleventy-verse-voice

Verses delivered in voice of choice.

## Goal

Automatically send one Psalm verse as an audio message each day using:

- Verse selection logic (random or sequential)
- ElevenLabs for TTS
- OpenClaw Signal channel (`openclaw message send`) for delivery
- Cron for scheduling

## Project Layout

- `docs/MVP-CHECKLIST.md` — development checklist + milestones
- `docs/PROJECT-OUTLINE.md` — project summary from Notion
- `src/` — Python implementation
- `scripts/run_daily_psalm.sh` — local runner script
- `cron/daily_psalm.cron` — cron template
- `.env.example` — required environment variables

## Quick Start

1. Copy env template:
   ```bash
   cp .env.example .env
   ```
2. Fill `.env` values.
3. Install dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
4. Run manually:
   ```bash
   scripts/run_daily_psalm.sh
   ```
5. When stable, install cron using `cron/daily_psalm.cron`.

## Notes

- Keep API keys in environment variables only.
- Do not commit `.env`.
- Start with one recipient until reliability is proven.
