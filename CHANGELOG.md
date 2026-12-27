# Changelog

All notable changes to this project are documented here. Dates are stated honestly: a release published today keeps today's date, and the original repository dates are labelled separately.

## [0.1.0] - 2026-12-27

Initial public release.

- Repository created: 2026-08-02.
- First commit committer date: 2026-07-26. This predates the repository creation date shown by GitHub, so it is labelled as the commit date, not the release date.
- Standard library only Python text normalizer: NFKD Unicode flattening to ASCII, optional lowercasing, optional ASCII punctuation stripping with `str.translate`, and whitespace collapsing.
- `None` returns an empty string and other non-string input is converted with `str()`.
- Five unit tests covering Unicode, whitespace, punctuation, disabled flags, and non-string input.
- Professional README, contributing guide, code of conduct, security policy, and issue and pull request templates added for this release.
