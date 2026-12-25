from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version(__package__ or "mckit_nuclides")
except PackageNotFoundError:  # pragma: no cover
    __version__ = "unknown"
