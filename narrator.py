import csv
import re

from config import LOG_FILE

def sessions():
    """Merge back-to-back rows of the same window."""
    result = []
    with open(LOG_FILE, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if result and result[-1]["title"] == row["title"]:
                result[-1]["seconds"] += int(row["seconds"])
            else:
                row["seconds"] = int(row["seconds"])
                result.append(row)
    return result


def name(title):
    """Turn a window title into the page or app you were actually on."""
    parts = title.replace("\u200b", "").split(" - ")
    if parts[-1].endswith("Edge") or parts[-1] in ("Google Chrome", "Brave"):
        parts = parts[:-1]
        if parts and re.fullmatch(r"Personal|Work|Profile \d+", parts[-1]):
            parts = parts[:-1]
        page = " on ".join(parts) or "the browser"
        return re.sub(r" and \d+ more pages?", "", page)
    return parts[-1]


def script():
    data = sessions()
    if not data:
        return ["The student did nothing at all. Remarkable."]
    lines = []
    for s in data:
        if s["title"] == "NarratOr" or re.search(r"python\s+(main|app)\.py", s["title"]):
            continue
        lines.append(f"At {s['time']}. The student opens {name(s['title'])}.")
    return lines


def narrate(voice=False):
    lines = script()
    print("\n".join(lines))
    if voice:
        import pyttsx3
        engine = pyttsx3.init()
        engine.setProperty("rate", 150)
        engine.say(" ".join(lines))
        engine.runAndWait()
