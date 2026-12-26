# NarratOr
You procrastinate. It narrates. (Windows)

## Run
    pip install -r requirements.txt
    python main.py track            # Ctrl+C to stop
    python main.py replay --voice   # drop --voice for text only

## Edit
- config.py: apps in each category and private words
- narrator.py: the documentary lines

The log stays on your laptop. Only titles matching PRIVATE words are hidden,
so check the list. Each new `track` run overwrites the old log.
