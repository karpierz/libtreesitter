# flake8-in-file-ignores: noqa: E402

# Copyright (c) 2026 Adam Karpierz
# SPDX-License-Identifier: MIT

from __future__ import annotations

import ctypes
from pathlib import Path
from functools import partial

__all__ = ("DLL_PATH", "DLL", "dlclose", "CFUNC")

here = Path(__file__).resolve().parent
DLL_PATH = here/"tree_sitter.pyd"

from ctypes  import CDLL as _DLL
from _ctypes import dlclose  # type: ignore[attr-defined]
from ctypes  import CFUNCTYPE as CFUNC

DLL = partial(_DLL, mode=ctypes.RTLD_GLOBAL)
