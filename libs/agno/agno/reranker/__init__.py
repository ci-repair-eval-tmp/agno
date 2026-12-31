from typing import TYPE_CHECKING, Any

from agno.reranker.base import Reranker

if TYPE_CHECKING:
    from agno.reranker.cohere import CohereReranker
    from agno.reranker.infinity import InfinityReranker

__all__ = ["Reranker", "CohereReranker", "InfinityReranker"]


def __getattr__(name: str) -> Any:
    # Import concrete rerankers lazily so that importing ``agno.reranker`` (or
    # ``agno.reranker.base``) does not require the optional ``cohere`` and
    # ``infinity_client`` dependencies to be installed.
    if name == "CohereReranker":
        from agno.reranker.cohere import CohereReranker

        return CohereReranker
    if name == "InfinityReranker":
        from agno.reranker.infinity import InfinityReranker

        return InfinityReranker
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
