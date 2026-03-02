from __future__ import annotations

from lsp_utils import NpmClientHandler
from typing import final
from typing import override
import os


def plugin_loaded() -> None:
    LspChialispPlugin.setup()


def plugin_unloaded() -> None:
    LspChialispPlugin.cleanup()


@final
class LspChialispPlugin(NpmClientHandler):
    package_name = str(__package__)
    server_directory = 'chialisp-language-server'
    server_binary_path = os.path.join(server_directory, 'runner', 'runner.js')
    skip_npm_install = True

    @classmethod
    @override
    def required_node_version(cls) -> str:
        return '>=14.16.0'
