from typing import TYPE_CHECKING, Any

from agno.reranker.base import Reranker

if TYPE_CHECKING:
    from agno.reranker.cohere import CohereReranker
    from agno.reranker.infinity import InfinityReranker

__all__ = ["Reranker", "CohereReranker", "InfinityReranker"]

# The concrete rerankers depend on optional third-party packages (`cohere` and
# `infinity_client`). Import them lazily so that importing `agno.reranker.base`
# (which happens from the vector database modules) does not require every
# optional reranker dependency to be installed.
_LAZY_IMPORTS = {
    "CohereReranker": "agno.reranker.cohere",
    "InfinityReranker": "agno.reranker.infinity",
}


def __getattr__(name: str) -> Any:
    module_path = _LAZY_IMPORTS.get(name)
    if module_path is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    from importlib import import_module

    module = import_module(module_path)
    value = getattr(module, name)
    globals()[name] = value
    return value
