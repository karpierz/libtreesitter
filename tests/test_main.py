# Copyright (c) 2026 Adam Karpierz
# SPDX-License-Identifier: MIT

import unittest
from unittest import mock
import sys

import libtreesitter as ts


class MainTestCase(unittest.TestCase):

    def setUp(self):
        pass

    def test_dll_nonexistent(self):
        from pathlib import Path
        real_exists=Path.exists

        def fake_exists(path):
            return False if path.name == "tree_sitter.pyd" else real_exists(path)

        self._clear_platform_modules()
        try:
            # with mock.patch("sysconfig.get_config_var",
            #                 return_value=".nonexistent"), \
            with mock.patch.object(Path, "exists", autospec=True,
                                   side_effect=fake_exists), \
                 self.assertRaises(ImportError) as exc:
                import libtreesitter._platform
        finally:
            self._clear_platform_modules()
        import libtreesitter._platform
        self.assertIn("Shared library not found: ", str(exc.exception))

    def _clear_platform_modules(self):
        for name in ("libtreesitter._platform.windows",
                     "libtreesitter._platform.linux",
                     "libtreesitter._platform.macos",
                     "libtreesitter._platform"):
            sys.modules.pop(name, None)

    def test_main(self):
        pass
