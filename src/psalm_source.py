from __future__ import annotations

import json
import random
from dataclasses import dataclass
from pathlib import Path

import requests


@dataclass
class Verse:
    reference: str
    text: str


def _fetch_chapter(chapter: int) -> dict:
    url = f"https://bible-api.com/psalms+{chapter}?translation=kjv"
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return response.json()


def get_random_psalm_verse() -> Verse:
    chapter = random.randint(1, 150)
    data = _fetch_chapter(chapter)
    verses = data.get("verses") or []
    if not verses:
        raise RuntimeError(f"No verses returned for Psalm {chapter}")

    selected = random.choice(verses)
    reference = f"Psalm {selected['chapter']}:{selected['verse']}"
    text = (selected.get("text") or "").strip()
    return Verse(reference=reference, text=text)


def get_sequential_psalm_verse(state_file: Path) -> Verse:
    state_file.parent.mkdir(parents=True, exist_ok=True)

    chapter = 1
    verse_number = 1
    if state_file.exists():
        data = json.loads(state_file.read_text(encoding="utf-8"))
        chapter = int(data.get("chapter", 1))
        verse_number = int(data.get("verse", 1))

    chapter_data = _fetch_chapter(chapter)
    verses = chapter_data.get("verses") or []
    if not verses:
        raise RuntimeError(f"No verses returned for Psalm {chapter}")

    # Find current verse in chapter; fallback to first verse if out of range.
    verse = next((v for v in verses if int(v.get("verse", 0)) == verse_number), verses[0])
    reference = f"Psalm {verse['chapter']}:{verse['verse']}"
    text = (verse.get("text") or "").strip()

    # Advance state.
    next_index = verses.index(verse) + 1
    if next_index < len(verses):
        next_chapter = chapter
        next_verse = int(verses[next_index].get("verse", verse_number + 1))
    else:
        next_chapter = 1 if chapter >= 150 else chapter + 1
        next_verse = 1

    state_file.write_text(
        json.dumps({"chapter": next_chapter, "verse": next_verse}, indent=2),
        encoding="utf-8",
    )

    return Verse(reference=reference, text=text)
