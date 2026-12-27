# Contributing

Thanks for helping improve Text Normalizer From Scratch.

## Setup

Use Python 3.9 or newer. No runtime dependencies are needed. For pytest, install the pinned test dependency:

```bash
pip install -r requirements.txt
```

## Before you change behavior

Normalization is a data decision, not only a code decision. Deleting punctuation, flattening accents, or lowercasing changes what a downstream model sees. Open an issue first for any behavior change and include a raw input, the current output, and the output you propose.

## Tests

Run the full suite before opening a pull request:

```bash
python -m unittest discover -s tests -v
```

Add a test in `tests/test_normalizer.py` for every new behavior or fixed edge case.

## Pull requests

Keep one change per pull request, describe the input and output effect, and list the test command you ran.
