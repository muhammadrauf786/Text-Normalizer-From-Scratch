# Changelog

All notable changes to this project are documented here. Dates are stated honestly: a release published today keeps today's date, and the original repository dates are labelled separately.

## [Unreleased] - 2027-01-02

- Fixed words being glued together when punctuation had no space around it: `hello,world`, `well-known` and an em dash between words now stay two words instead of becoming one. Punctuation becomes a space, an apostrophe between letters is still deleted (`don't` -> `dont`), and a dot or comma between digits is kept (`3.14`, `1,000`).
- Letters that NFKD cannot decompose are no longer deleted: `straße` -> `strasse`, `Æsop` -> `aesop`, `Łódź` -> `lodz`, `smørrebrød` -> `smorrebrod`.
- Typographic punctuation becomes its ASCII equivalent before the punctuation step, so curly quotes, dashes and an ellipsis follow the `strip_punctuation` flag instead of vanishing.
- A zero width space, a control character, a symbol or an emoji between words now acts as a separator instead of joining the words or surviving into the output.
- Tests grew from 5 to 11, all passing with `python -m unittest discover -s tests -v`.

## [0.1.0] - 2026-12-27

Initial public release.

- Repository created: 2026-08-02.
- First commit committer date: 2026-07-26. This predates the repository creation date shown by GitHub, so it is labelled as the commit date, not the release date.
- Standard library only Python text normalizer: NFKD Unicode flattening to ASCII, optional lowercasing, optional ASCII punctuation stripping with `str.translate`, and whitespace collapsing.
- `None` returns an empty string and other non-string input is converted with `str()`.
- Five unit tests covering Unicode, whitespace, punctuation, disabled flags, and non-string input.
- Professional README, contributing guide, code of conduct, security policy, and issue and pull request templates added for this release.
