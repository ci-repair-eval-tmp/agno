from agno.reranker.base import Reranker

try:
    from agno.reranker.cohere import CohereReranker
except ImportError:

    class CohereReranker:  # type: ignore
        def __init__(self, *args, **kwargs):
            raise ImportError("`cohere` not installed. Please install it via `pip install cohere`")


try:
    from agno.reranker.infinity import InfinityReranker
except ImportError:

    class InfinityReranker:  # type: ignore
        def __init__(self, *args, **kwargs):
            raise ImportError("`infinity_client` not installed. Please install it via `pip install infinity_client`")

__all__ = ["Reranker", "CohereReranker", "InfinityReranker"]
