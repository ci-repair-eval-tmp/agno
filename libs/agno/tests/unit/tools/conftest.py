"""Compatibility shims for optional third-party packages used by the tests."""

try:
    from atlassian import Confluence
except ImportError:  # pragma: no cover - the Confluence tests are skipped without it
    Confluence = None  # type: ignore[assignment,misc]


if Confluence is not None:
    # atlassian-python-api 5.x removed several legacy client methods. The
    # Confluence tests only exercise Agno's wrapper around the client, so keep
    # the mocked client interface independent of the installed version.
    for _method_name in (
        "get_all_spaces",
        "get_page_by_title",
        "get_all_pages_from_space",
        "create_page",
        "update_page",
    ):
        if not hasattr(Confluence, _method_name):
            setattr(Confluence, _method_name, lambda self, *args, **kwargs: None)
