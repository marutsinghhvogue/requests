"""
requests.compat
~~~~~~~~~~~~~~~

This module previously handled import compatibility issues
between Python 2 and Python 3. It remains for backwards
compatibility until the next major version.
"""

# pyright: reportUnusedImport=false

from __future__ import annotations

import importlib
import sys
from types import ModuleType
from typing import TYPE_CHECKING

# -------
# urllib3
# -------
from urllib3 import (  # type: ignore[attr-defined, unused-ignore]
    __version__ as urllib3_version,
)

# Detect which major version of urllib3 is being used.
try:
    is_urllib3_1 = int(urllib3_version.split(".")[0]) == 1
except (TypeError, AttributeError):
    # If we can't discern a version, prefer old functionality.
    is_urllib3_1 = True

# -------------------
# Character Detection
# -------------------


def _resolve_char_detection() -> ModuleType | None:
    """Find supported character detection libraries."""
    chardet = None
    for lib in ("chardet", "charset_normalizer"):
        if chardet is None:
            try:
                chardet = importlib.import_module(lib)
            except ImportError:
                pass
    return chardet


if TYPE_CHECKING:
    import chardet as chardet
else:
    chardet = _resolve_char_detection()

# -------
# Pythons
# -------

# Syntax sugar.
_ver = sys.version_info

#: Python 2.x?
is_py2 = _ver[0] == 2

#: Python 3.x?
is_py3 = _ver[0] == 3

# json/simplejson module import resolution
has_simplejson = False
try:
    import simplejson as json  # type: ignore[import-not-found, import-untyped, unused-ignore]

    has_simplejson = True
except ImportError:
    import json

if has_simplejson:
    from simplejson import (  # type: ignore[import-not-found, import-untyped, unused-ignore]
        JSONDecodeError as JSONDecodeError,
    )
else:
    from json import JSONDecodeError as JSONDecodeError

# Keep OrderedDict for backwards compatibility.
from collections import OrderedDict as OrderedDict
from collections.abc import Callable as Callable
from collections.abc import Mapping as Mapping
from collections.abc import MutableMapping as MutableMapping
from http import cookiejar as _cookiejar
from http.cookies import Morsel as Morsel
from io import StringIO as StringIO

cookielib = _cookiejar

# --------------
# Legacy Imports
# --------------
from urllib.parse import (
    quote as quote,
    quote_plus as quote_plus,
    unquote as unquote,
    unquote_plus as unquote_plus,
    urldefrag as urldefrag,
    urlencode as urlencode,
    urljoin as urljoin,
    urlparse as urlparse,
    urlsplit as urlsplit,
    urlunparse as urlunparse,
)
from urllib.request import (  # type: ignore[attr-defined, unused-ignore]  # https://github.com/python/cpython/issues/145331
    getproxies as getproxies,
    getproxies_environment as getproxies_environment,
    parse_http_list as parse_http_list,
    proxy_bypass as proxy_bypass,
    proxy_bypass_environment as proxy_bypass_environment,
)

builtin_str = str
str = str
bytes = bytes
basestring = (str, bytes)
numeric_types = (int, float)
integer_types = (int,)
