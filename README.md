# PySpaceEnv

[![CI](https://github.com/HvKOkla/PySpaceEnv/actions/workflows/ci.yml/badge.svg)](https://github.com/HvKOkla/PySpaceEnv/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Space environment models for aerospace applications.

## Models

- US Standard Atmosphere 1976 (`pyspaceenv.atmosphere`) — temperature, pressure, density from 0 to 86 km
- Earth shadow / eclipse geometry (`pyspaceenv.eclipse`) — cylindrical shadow model
- Physical constants (`pyspaceenv.constants`)

## Installation

```bash
git clone https://github.com/HvKOkla/PySpaceEnv.git
cd PySpaceEnv
pip install -e .
```

## Quick start

```python
from pyspaceenv.atmosphere import density
from pyspaceenv.eclipse import is_in_shadow

print(density(0.0))  # 1.225 kg/m^3 at sea level
```

## Development

```bash
pip install -r requirements-dev.txt
pytest -v
ruff check src tests
```

## License

MIT
```
