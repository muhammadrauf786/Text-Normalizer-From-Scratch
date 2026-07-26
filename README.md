# Custom Text Normalizer From Scratch

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a high-performance **Text Normalizer** in Python without relying on heavy NLP frameworks like `nltk` or `spacy`. Standardizing text (lowercasing, punctuation stripping, unicode flattening, and whitespace collapsing) is a critical prerequisite for accurate tokenization and vector embeddings in NLP pipelines.

> **White-Hat Educational Disclaimer:** This tool is purely for educational backend engineering and NLP demonstration. It complies fully with GitHub's Terms of Service and Community Guidelines. 

## Features
- **Unicode Flattening:** Uses `unicodedata` NFKD normalization to cleanly strip diacritics and accents (e.g., `café` -> `cafe`).
- **High-Speed Stripping:** Employs `str.translate` which is natively implemented in C, running significantly faster than Regex for punctuation removal.
- **Configurable Pipeline:** Easily toggle lowercasing and punctuation stripping based on specific model requirements (e.g., BERT relies on casing, while standard TF-IDF might not).

## Setup
1. Clone the repository.
2. (Optional) Install `pytest`:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the module to test the normalizer:
```bash
python src/normalizer.py
```

Run tests using:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
