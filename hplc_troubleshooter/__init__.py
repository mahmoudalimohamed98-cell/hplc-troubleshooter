"""hplc-troubleshooter: an open knowledge base and toolkit for HPLC troubleshooting."""

__version__ = "0.1.0"

from .kb import KnowledgeBase, load  # noqa: E402

__all__ = ["KnowledgeBase", "load", "__version__"]
