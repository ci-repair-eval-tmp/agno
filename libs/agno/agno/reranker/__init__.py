from typing import TYPE_CHECKING, Any

from agno.reranker.base import Reranker

if TYPE_CHECKING:
    from agno.reranker.cohere import CohereReranker
    from agno.reranker.infinity import InfinityReranker

__all__ = ["Reranker", "CohereReranker", "InfinityReranker"]


def __getattr__(name: str) -> Any:
    """Lazily import optional rerankers so their dependencies are only required when used."""
    if name == "CohereReranker":
        from agno.reranker.cohere import CohereReranker

        return CohereReranker
    if name == "InfinityReranker":
        from agno.reranker.infinity import InfinityReranker

        return InfinityReranker
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
