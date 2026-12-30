from importlib import import_module
from typing import Any

from agno.reranker.base import Reranker

__all__ = ["Reranker", "CohereReranker", "InfinityReranker"]

_OPTIONAL_RERANKERS = {
    "CohereReranker": "agno.reranker.cohere",
    "InfinityReranker": "agno.reranker.infinity",
}


def __getattr__(name: str) -> Any:
    module_path = _OPTIONAL_RERANKERS.get(name)
    if module_path is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    return getattr(import_module(module_path), name)
