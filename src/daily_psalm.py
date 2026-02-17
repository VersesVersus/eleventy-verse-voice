from __future__ import annotations

import logging
import sys
from datetime import datetime
from pathlib import Path

from config import load_settings
from psalm_source import Verse, get_random_psalm_verse, get_sequential_psalm_verse
from signal_delivery import send_audio
from tts_elevenlabs import synthesize_speech


def setup_logging(log_dir: Path) -> None:
    log_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d")
    log_file = log_dir / f"daily_psalm_{timestamp}.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(log_file, encoding="utf-8"),
        ],
    )


def select_verse(mode: str, state_file: Path, fallback_reference: str, fallback_text: str) -> Verse:
    try:
        if mode == "sequential":
            return get_sequential_psalm_verse(state_file)
        return get_random_psalm_verse()
    except Exception as exc:
        logging.warning("Verse selection failed, using fallback. reason=%s", exc)
        return Verse(reference=fallback_reference, text=fallback_text)


def main() -> int:
    settings = load_settings()
    setup_logging(settings.log_dir)

    logging.info("Starting daily psalm pipeline | dry_run=%s", settings.dry_run)

    verse = select_verse(
        settings.verse_mode,
        settings.verse_state_file,
        settings.fallback_reference,
        settings.fallback_text,
    )
    logging.info("Selected verse: %s", verse.reference)

    message_text = f"{verse.reference}\n{verse.text}"
    output_audio = settings.tmp_dir / f"daily_psalm_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"

    try:
        synthesize_speech(
            api_key=settings.elevenlabs_api_key,
            voice_id=settings.elevenlabs_voice_id,
            model_id=settings.elevenlabs_model_id,
            text=message_text,
            output_path=output_audio,
        )
        logging.info("Audio generated: %s", output_audio)

        send_audio(
            signal_cli_path=settings.signal_cli_path,
            account=settings.signal_account,
            recipients=settings.signal_recipients,
            message_text=f"Daily Psalm — {verse.reference}",
            audio_path=output_audio,
            dry_run=settings.dry_run,
        )
        logging.info("Signal send step complete")
        return_code = 0
    except Exception as exc:
        logging.exception("Pipeline failed: %s", exc)
        return_code = 1
    finally:
        if output_audio.exists():
            output_audio.unlink(missing_ok=True)
            logging.info("Temp audio removed: %s", output_audio)

    logging.info("Pipeline finished | exit_code=%s", return_code)
    return return_code


if __name__ == "__main__":
    raise SystemExit(main())
