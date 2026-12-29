from typing import Any

from agno.reranker.base import Reranker
from agno.reranker.cohere import CohereReranker

__all__ = ["Reranker", "CohereReranker", "InfinityReranker"]


def __getattr__(name: str) -> Any:
    if name == "InfinityReranker":
        from agno.reranker.infinity import InfinityReranker

        return InfinityReranker
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
