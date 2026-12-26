from typing import Any

from agno.reranker.base import Reranker

__all__ = ["Reranker", "CohereReranker", "InfinityReranker"]


def __getattr__(name: str) -> Any:
    """Lazily import the rerankers that need optional dependencies.

    ``CohereReranker`` and ``InfinityReranker`` require the optional ``cohere`` and
    ``infinity_client`` packages. Importing them eagerly (as this module used to do)
    made importing anything under ``agno.reranker`` - and therefore every module that
    imports ``agno.reranker.base``, such as the vector databases - fail with an
    ``ImportError`` when those optional packages were not installed.
    """
    if name == "CohereReranker":
        from agno.reranker.cohere import CohereReranker

        return CohereReranker
    if name == "InfinityReranker":
        from agno.reranker.infinity import InfinityReranker

        return InfinityReranker
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
