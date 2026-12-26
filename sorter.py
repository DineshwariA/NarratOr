import json

from config import CATEGORIES, PRIVATE

TAG_FILE = "tags.json"
EXTRA = {
    "scroll": ["prime video", "hotstar", "snapchat", "twitter", "facebook", "pinterest", "steam"],
    "study": ["chatgpt", "claude", "geeksforgeeks", "w3schools", "google docs", "colab",
              "hackerrank", "python", "tutorial", "lecture", "notepad", "command prompt"],
}
try:
    with open(TAG_FILE, encoding="utf-8") as f:
        TAGS = json.load(f)
except (OSError, ValueError):
    TAGS = {}


def key(title):
    return title.split(" - ")[0].lower()


def clean(title):
    low = title.lower()
    return "Private window" if any(w in low for w in PRIVATE) else title


def tag(title, category):
    TAGS[key(title)] = category
    with open(TAG_FILE, "w", encoding="utf-8") as f:
        json.dump(TAGS, f)


def sort(title):
    if title == "Private window":
        return "mystery"
    if key(title) in TAGS:
        return TAGS[key(title)]
    low = title.lower()
    for words in (CATEGORIES, EXTRA):
        for category, items in words.items():
            if any(w in low for w in items):
                return category
    return "mystery"
