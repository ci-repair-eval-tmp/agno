from typing import Any

from agno.reranker.base import Reranker

__all__ = ["Reranker", "CohereReranker", "InfinityReranker"]


def __getattr__(name: str) -> Any:
    """Lazily import reranker implementations so optional dependencies are not required at import time."""
    if name == "CohereReranker":
        from agno.reranker.cohere import CohereReranker

        return CohereReranker
    if name == "InfinityReranker":
        from agno.reranker.infinity import InfinityReranker

        return InfinityReranker
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
