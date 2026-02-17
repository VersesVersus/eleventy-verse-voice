from __future__ import annotations

from pathlib import Path

import requests


def synthesize_speech(
    *,
    api_key: str,
    voice_id: str,
    model_id: str,
    text: str,
    output_path: Path,
) -> Path:
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY is required")
    if not voice_id:
        raise ValueError("ELEVENLABS_VOICE_ID is required")

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    headers = {
        "xi-api-key": api_key,
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
    }
    payload = {
        "text": text,
        "model_id": model_id,
        "voice_settings": {"stability": 0.45, "similarity_boost": 0.8},
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(response.content)
    return output_path
