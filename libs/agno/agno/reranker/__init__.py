from agno.reranker.base import Reranker
from agno.reranker.cohere import CohereReranker

try:
    from agno.reranker.infinity import InfinityReranker
except ImportError:

    class InfinityReranker:  # type: ignore
        def __init__(self, *args, **kwargs):
            raise ImportError("`infinity_client` not installed. Please install using `pip install infinity_client`")


__all__ = ["Reranker", "CohereReranker", "InfinityReranker"]
