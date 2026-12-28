from typing import Any

from agno.reranker.base import Reranker

__all__ = ["Reranker", "CohereReranker", "InfinityReranker"]


def __getattr__(name: str) -> Any:
    """Import optional reranker implementations lazily.

    Importing ``agno.reranker`` (or ``agno.reranker.base``) must not require the
    optional third-party clients used by the individual rerankers.  The
    dependencies are imported only when the corresponding class is requested.
    """
    if name == "CohereReranker":
        from agno.reranker.cohere import CohereReranker

        return CohereReranker
    if name == "InfinityReranker":
        from agno.reranker.infinity import InfinityReranker

        return InfinityReranker
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
