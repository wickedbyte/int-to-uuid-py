# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-03-25

### Added

- Initial release
- `IntegerId` dataclass with validation
- `encode()` function to convert IntegerId to Version 8 UUID
- `decode()` function to convert Version 8 UUID back to IntegerId
- Full test suite validated against 36 official test vectors
- Type annotations with PEP 561 py.typed marker
- CI pipeline for Python 3.10-3.13

[1.0.0]: https://github.com/wickedbyte/int-to-uuid-py/releases/tag/v1.0.0
