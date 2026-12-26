INTERVAL = 3  # seconds between checks
LOG_FILE = "activity_log.csv"

# Titles containing these words are saved as "Private window"
PRIVATE = ["password", "bank", "incognito", "inprivate", "private browsing", "whatsapp", "gmail"]

# Checked top to bottom: first match wins
CATEGORIES = {
    "scroll": ["youtube", "instagram", "netflix", "reddit", "spotify", "discord"],
    "study": ["visual studio code", "pycharm", "jupyter", "github", "stack overflow", ".pdf", "word", "leetcode"],
}
