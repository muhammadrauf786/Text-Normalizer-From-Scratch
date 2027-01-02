# Text Normalizer From Scratch: Text Normalization in Python

A small Python text normalizer for NLP preprocessing, built with only the standard library. It flattens Unicode accents, optionally lowercases, optionally strips ASCII punctuation, and collapses whitespace, so messy input becomes one consistent string before tokenization, search indexing, or TF-IDF style features.

![License](https://img.shields.io/badge/license-MIT-blue.svg)

Read the full guide: [Text Normalization in Python](https://muhammadrauf.com/text-normalization-in-python/)

## Features

- Unicode flattening with `unicodedata.normalize("NFKD", text)`, so `Café` becomes `cafe` after lowercasing and the ligature in `ﬁle` becomes `file`. Letters NFKD cannot decompose are mapped first, so `straße` becomes `strasse`, `Æsop` becomes `aesop` and `Łódź` becomes `lodz` instead of losing letters. Typographic punctuation becomes its ASCII equivalent, so curly quotes, an em dash and an ellipsis behave like `"`, `-` and `...`.
- Optional lowercasing with the `lowercase` flag, on by default.
- Optional ASCII punctuation stripping that never joins words: punctuation becomes a space, so `hello,world` and `well-known` stay two words. An apostrophe between letters is deleted (`don't` becomes `dont`) and a dot or comma between digits is kept (`3.14` and `1,000` stay intact).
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
Raw: 'Well-known words–like straße–stay readable.' -> Normalized: 'well known words like strasse stay readable'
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

1. Unicode normalization: special letters and typographic punctuation are mapped to ASCII first, then NFKD decomposition drops accents. A remaining punctuation mark, symbol, separator or control character becomes a space so words are never glued together, while letters with no ASCII form are dropped.
2. Lowercasing, only when `lowercase=True`.
3. Punctuation removal, only when `strip_punctuation=True`. ASCII punctuation in `string.punctuation` becomes a space, except an apostrophe between letters, which is deleted, and a dot or comma between digits, which is kept.
4. Whitespace collapsing and trimming, always.

## Testing

The test file uses `unittest`, so it runs without installing anything:

```bash
python -m unittest discover -s tests -v
```

Checked on 2 January 2027: 11 tests ran and passed, covering Unicode normalization, whitespace collapsing, punctuation stripping, disabled flags, non-string input, punctuation never joining words, apostrophes and decimal numbers, letters without an ASCII decomposition, typographic punctuation, and invisible or control characters. With pytest installed, `pytest tests/` runs the same file.

## Limitations

- This is mostly ASCII flattening, not full transliteration. A small set of Latin letters is mapped (`ß`, `æ`, `œ`, `ø`, `ł` and similar), but other characters with no ASCII decomposition are deleted, for example Chinese characters disappear instead of becoming pinyin.
- Punctuation becomes a space, so `10/10` becomes `10 10` and an email address or URL breaks into separate words. Only an apostrophe between letters is deleted and only a dot or comma between digits is kept. Check whether that hurts your task before using it for sentiment or number heavy text.
- Symbols with no ASCII equivalent, such as a currency sign or emoji, become a space. They keep the word boundary but carry no meaning into the output.
- No stemming, lemmatization, stop word removal, contraction expansion, HTML removal, or URL removal. It is one preprocessing step, not a full NLP pipeline.
- Lowercasing uses `str.lower()`, not `str.casefold()`, so special case folding rules are not applied.
- Transformer models such as BERT usually expect their own tokenizer handling. Aggressive normalization can remove signal those models use.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please open an issue first for behavior changes, because normalization choices change downstream model input.

## License

MIT License. See the [LICENSE](LICENSE) file. The license holder named in that file is Shahzad Sial.

Maintainer: Muhammad Rauf, [AI Solutions](https://muhammadrauf.com/ai-solutions/)
