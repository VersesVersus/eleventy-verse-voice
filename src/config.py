from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

try:
    from dotenv import load_dotenv as _load_dotenv  # type: ignore

    def load_dotenv(path: str = ".env", override: bool = True) -> None:
        _load_dotenv(path, override=override)
except Exception:
    def load_dotenv(path: str = ".env", override: bool = True) -> None:  # minimal fallback
        env_path = Path(path)
        if not env_path.exists():
            return
        for raw in env_path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if override or key not in os.environ:
                os.environ[key] = value


@dataclass
class Settings:
    verse_mode: str
    verse_state_file: Path
    fallback_reference: str
    fallback_text: str

    elevenlabs_api_key: str
    elevenlabs_voice_id: str
    elevenlabs_model_id: str

    signal_cli_path: str
    signal_account: str
    signal_recipients: list[str]

    tmp_dir: Path
    log_dir: Path
    dry_run: bool


def _parse_bool(value: str, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _parse_list(value: str) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def load_settings() -> Settings:
    load_dotenv(override=True)

    return Settings(
        verse_mode=os.getenv("VERSE_MODE", "random").strip().lower(),
        verse_state_file=Path(os.getenv("VERSE_STATE_FILE", ".state/verse_state.json")),
        fallback_reference=os.getenv("FALLBACK_REFERENCE", "Psalm 23:1"),
        fallback_text=os.getenv("FALLBACK_TEXT", "The LORD is my shepherd; I shall not want."),
        elevenlabs_api_key=os.getenv("ELEVENLABS_API_KEY", ""),
        elevenlabs_voice_id=os.getenv("ELEVENLABS_VOICE_ID", ""),
        elevenlabs_model_id=os.getenv("ELEVENLABS_MODEL_ID", "eleven_multilingual_v2"),
        signal_cli_path=os.getenv("SIGNAL_CLI_PATH", "/opt/signal-cli/bin/signal-cli"),
        signal_account=os.getenv("SIGNAL_ACCOUNT", ""),
        signal_recipients=_parse_list(os.getenv("SIGNAL_RECIPIENTS", "")),
        tmp_dir=Path(os.getenv("TMP_DIR", ".tmp")),
        log_dir=Path(os.getenv("LOG_DIR", "logs")),
        dry_run=_parse_bool(os.getenv("DRY_RUN", "true"), default=True),
    )
