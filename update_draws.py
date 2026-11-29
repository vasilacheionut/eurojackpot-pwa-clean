import json
import re
from datetime import datetime
from pathlib import Path

JSON_PATH = Path("draws.json")
DATE_RE = re.compile(r"^(\d{2})\.(\d{2})\.(\d{4})$")


def parse_date(date_str: str) -> datetime | None:
    if not isinstance(date_str, str):
        return None
    m = DATE_RE.match(date_str.strip())
    if not m:
        return None
    day, month, year = int(m.group(1)), int(m.group(2)), int(m.group(3))
    try:
        return datetime(year, month, day)
    except ValueError:
        return None


def normalize_draw(item: dict) -> dict | None:
    if not isinstance(item, dict):
        return None
    date_str = str(item.get("date", "")).strip()
    dt = parse_date(date_str)
    if not dt:
        return None

    main_raw = item.get("mainNumbers", [])
    euro_raw = item.get("euroNumbers", [])

    if not isinstance(main_raw, list) or len(main_raw) != 5:
        return None
    if not isinstance(euro_raw, list) or len(euro_raw) != 2:
        return None

    try:
        main_nums = sorted(int(x) for x in main_raw)
        euro_nums = sorted(int(x) for x in euro_raw)
    except (TypeError, ValueError):
        return None

    if any(n < 1 or n > 50 for n in main_nums) or len(set(main_nums)) != 5:
        return None
    if any(n < 1 or n > 12 for n in euro_nums) or len(set(euro_nums)) != 2:
        return None

    return {
        "date": date_str,
        "year": dt.year,
        "mainNumbers": main_nums,
        "euroNumbers": euro_nums,
    }


def load_existing_draws(path: Path) -> list[dict]:
    if not path.exists():
        return []
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, list):
        items = raw
    elif isinstance(raw, dict) and isinstance(raw.get("draws"), list):
        items = raw["draws"]
    else:
        items = []

    by_date: dict[str, dict] = {}
    for item in items:
        norm = normalize_draw(item)
        if norm:
            by_date[norm["date"]] = norm

    sorted_draws = sorted(
        by_date.values(),
        key=lambda d: parse_date(d["date"]) or datetime.min,
        reverse=True,
    )
    return sorted_draws


def main() -> None:
    draws = load_existing_draws(JSON_PATH)
    JSON_PATH.write_text(
        json.dumps(draws, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Salvate {len(draws)} extrageri în {JSON_PATH}.")


if __name__ == "__main__":
    main()
