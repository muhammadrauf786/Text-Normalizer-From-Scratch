# Text Normalizer From Scratch: Text Normalization in Python

A small Python text normalizer for NLP preprocessing, built with only the standard library. It flattens Unicode accents, optionally lowercases, optionally strips ASCII punctuation, and collapses whitespace, so messy input becomes one consistent string before tokenization, search indexing, or TF-IDF style features.

![License](https://img.shields.io/badge/license-MIT-blue.svg)

Read the full guide: [Text Normalization in Python](https://muhammadrauf.com/text-normalization-in-python/)

## Features

- Unicode flattening with `unicodedata.normalize("NFKD", text)`, then ASCII encoding with errors ignored, so `Café` becomes `cafe` after lowercasing and the ligature in `ﬁle` becomes `file`.
- Optional lowercasing with the `lowercase` flag, on by default.
- Optional ASCII punctuation stripping with `str.translate` and a translation table built once in the constructor from `string.punctuation`.
- Whitespace collapsing with the regular expression `\s+`, so spaces, tabs, and newlines become one space and the ends are trimmed.
- Safe input handling: `None` returns an empty string and other non-string values are converted with `str()`, so `12345` becomes `"12345"`.
- No runtime dependencies. `requirements.txt` only pins `pytest==8.0.0` for tests.

## Installation

Prerequisite: Python 3.9 or newer, as stated in the project requirements document. The code itself uses only `re`, `string`, and `unicodedata` from the standard library.

```bash
git clone https://github.com/muhammadrauf786/Text-Normalizer-From-Scratch.git
cd Text-Normalizer-From-Scratch
```

Optional, only for running the test suite with pytest:

```bash
pip install -r requirements.txt
```

## Usage

Run the built-in demo:

```bash
python src/normalizer.py
```

Output:

```text
Normalizing texts:
Raw: 'Café au lait is very good!' -> Normalized: 'cafe au lait is very good'
Raw: 'This    has\n\n\ttoo much   whitespace.' -> Normalized: 'this has too much whitespace'
Raw: 'Hello, World! How are you doing today??' -> Normalized: 'hello world how are you doing today'
```

Use it in your own code from the repository root:

```python
from src.normalizer import TextNormalizer

normalizer = TextNormalizer(lowercase=True, strip_punctuation=True)
print(normalizer.normalize("Mötley Crüe!!!"))
# motley crue

gentle = TextNormalizer(lowercase=False, strip_punctuation=False)
print(gentle.normalize("HELLO, World!"))
# HELLO, World!
```

## How it works

`TextNormalizer.normalize` runs four steps in a fixed order:

1. Unicode normalization: NFKD decomposition, then ASCII encoding that drops characters with no ASCII form.
2. Lowercasing, only when `lowercase=True`.
3. Punctuation removal, only when `strip_punctuation=True`. Only ASCII punctuation in `string.punctuation` is removed.
4. Whitespace collapsing and trimming, always.

## Testing

The test file uses `unittest`, so it runs without installing anything:

```bash
python -m unittest discover -s tests -v
```

Checked on 27 December 2026: 5 tests ran and passed, covering Unicode normalization, whitespace collapsing, punctuation stripping, disabled flags, and non-string input. With pytest installed, `pytest tests/` runs the same file.

## Limitations

- This is ASCII flattening, not transliteration. Characters with no ASCII decomposition are deleted, for example Chinese characters disappear instead of becoming pinyin.
- Punctuation is deleted, not replaced with a space. `don't` becomes `dont` and `10/10` becomes `1010`. Check whether that hurts your task before using it for sentiment or number heavy text.
- Only ASCII punctuation is stripped. Symbols outside `string.punctuation` that survive the ASCII step are not handled separately.
- No stemming, lemmatization, stop word removal, contraction expansion, HTML removal, or URL removal. It is one preprocessing step, not a full NLP pipeline.
- Lowercasing uses `str.lower()`, not `str.casefold()`, so special case folding rules are not applied.
- Transformer models such as BERT usually expect their own tokenizer handling. Aggressive normalization can remove signal those models use.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please open an issue first for behavior changes, because normalization choices change downstream model input.

## License

MIT License. See the [LICENSE](LICENSE) file. The license holder named in that file is Shahzad Sial.

Maintainer: Muhammad Rauf, [AI Solutions](https://muhammadrauf.com/ai-solutions/)
