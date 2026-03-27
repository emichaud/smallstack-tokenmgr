# smallstack-tokenmgr

API token management UI for Django SmallStack. Create, view, revoke, and monitor API tokens through a web interface.

## Installation

```bash
pip install smallstack-tokenmgr
```

Add to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...
    "smallstack_tokenmgr",
]
```

Add to your URL configuration:

```python
path("tokens/", include("smallstack_tokenmgr.urls")),
```

Add context processor:

```python
"smallstack_tokenmgr.context_processors.tokenmgr_settings",
```

Set the base template:

```python
TOKENMGR_BASE_TEMPLATE = "smallstack/base.html"
```
