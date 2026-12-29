import json
import re
from pathlib import Path
from typing import TypedDict


class SkillResult(TypedDict):
    canonical_skills: list[str]
    matched_aliases: list[str]


TAXONOMY_PATH = Path(__file__).resolve().parents[3] / "data" / "taxonomy.json"


def load_taxonomy() -> dict[str, list[str]]:
    with TAXONOMY_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def build_pattern(alias: str) -> re.Pattern[str]:
    """Match complete skill aliases, including punctuation and spaces."""
    parts = alias.strip().split()
    escaped = r"\s+".join(re.escape(part) for part in parts)

    return re.compile(
        rf"(?<![A-Za-z0-9_+#.]){escaped}(?![A-Za-z0-9_+#.])",
        re.IGNORECASE,
    )


def extract_skills(text: str) -> SkillResult:
    if not text or not text.strip():
        return {
            "canonical_skills": [],
            "matched_aliases": [],
        }

    taxonomy = load_taxonomy()
    candidates = []

    for canonical, aliases in taxonomy.items():
        for alias in aliases:
            pattern = build_pattern(alias)

            for match in pattern.finditer(text):
                candidates.append(
                    (match.start(), match.end(), canonical, match.group(0))
                )

    candidates.sort(key=lambda item: (item[0], -(item[1] - item[0])))

    found_skills = set()
    matched_aliases = []
    seen_aliases = set()
    last_end = -1

    for start, end, canonical, raw_alias in candidates:
        if start < last_end:
            continue

        found_skills.add(canonical)
        alias_key = raw_alias.casefold()

        if alias_key not in seen_aliases:
            matched_aliases.append(raw_alias)
            seen_aliases.add(alias_key)

        last_end = end

    return {
        "canonical_skills": sorted(found_skills),
        "matched_aliases": matched_aliases,
    }
