# IntelFactor Inference Engine

Python software for manufacturing inspection and root cause analysis at the edge. For a small, hardware-free example of the order review workflow, see [Production Proof](https://github.com/tonesgainz/intelfactor-production-proof).

## Explore the repository

- [Packages](packages/) groups inference, ingestion, policy, and visibility code.
- [Tests](tests/) contains the pytest suite.
- [Project configuration](pyproject.toml) defines Python 3.10+ requirements, optional dependencies, and CLI entry points.
- [Deployment files](deploy/) describe environment-specific setups.

Run `make help` at the repository root to list available targets. Review the [Makefile](Makefile) and the target environment before running build, push, or deployment commands.

The project metadata identifies this software as proprietary. Keep customer images, credentials, and site configuration out of public issues.
