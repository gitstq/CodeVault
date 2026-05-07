"""
CodeVault - Lightweight Terminal Code Snippet Intelligent Management Engine
轻量级终端代码片段智能管理引擎

A zero-dependency, local-first code snippet manager with AI-powered recommendations,
fuzzy search, syntax highlighting, and multi-format import/export support.
"""

__version__ = "1.0.0"
__author__ = "gitstq"
__description__ = "Lightweight Terminal Code Snippet Intelligent Management Engine"

from .core import CodeVault, Snippet
from .search import FuzzySearchEngine
from .storage import StorageEngine
from .tui import run_tui

__all__ = [
    "CodeVault",
    "Snippet", 
    "FuzzySearchEngine",
    "StorageEngine",
    "run_tui",
]
