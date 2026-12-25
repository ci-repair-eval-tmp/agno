from agno.tools.decorator import tool
from agno.tools.function import Function, FunctionCall
from agno.tools.toolkit import Toolkit

__all__ = [
    "tool",
    "Function",
    "FunctionCall",
    "Toolkit",
]


def __getattr__(name: str):
    """Expose moved tool modules at their legacy import paths.

    ``azure_openai`` lives in ``agno.tools.models.azure_openai``; importing it
    lazily preserves ``agno.tools.azure_openai`` for downstream code and
    unittest.mock patch targets without introducing an import cycle.
    """
    if name == "azure_openai":
        from agno.tools.models import azure_openai

        return azure_openai
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
