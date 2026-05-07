"""
CodeVault Core Module - Main classes and data models
"""

import json
import hashlib
import re
from datetime import datetime
from typing import Optional, List, Dict, Any, Set
from dataclasses import dataclass, field, asdict
from pathlib import Path
import os


@dataclass
class Snippet:
    """
    Code snippet data model
    
    Represents a single code snippet with metadata, tags, and content.
    """
    id: str
    title: str
    code: str
    language: str
    description: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())
    usage_count: int = 0
    favorite: bool = False
    folder: str = "default"
    source: str = ""  # Source URL or reference
    
    def __post_init__(self):
        """Validate and normalize data after initialization"""
        if not self.id:
            self.id = self._generate_id()
        self.tags = [t.lower().strip() for t in self.tags if t.strip()]
        self.language = self.language.lower().strip()
    
    def _generate_id(self) -> str:
        """Generate unique ID based on content hash"""
        content = f"{self.title}{self.code}{self.language}"
        return hashlib.md5(content.encode()).hexdigest()[:12]
    
    def update_timestamp(self):
        """Update the updated_at timestamp"""
        self.updated_at = datetime.now().isoformat()
    
    def increment_usage(self):
        """Increment usage count"""
        self.usage_count += 1
        self.update_timestamp()
    
    def matches_query(self, query: str) -> bool:
        """Check if snippet matches a search query"""
        query_lower = query.lower()
        return (
            query_lower in self.title.lower() or
            query_lower in self.description.lower() or
            query_lower in self.code.lower() or
            any(query_lower in tag for tag in self.tags) or
            query_lower == self.language.lower()
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Snippet":
        """Create Snippet from dictionary"""
        return cls(**data)
    
    def get_preview(self, max_lines: int = 5, max_width: int = 60) -> str:
        """Get a preview of the code"""
        lines = self.code.strip().split("\n")[:max_lines]
        preview = "\n".join(lines)
        if len(self.code.strip().split("\n")) > max_lines:
            preview += "\n..."
        return preview


class CodeVault:
    """
    Main CodeVault class - Code snippet management engine
    
    Provides comprehensive snippet management with:
    - CRUD operations for snippets
    - Tag-based organization
    - Folder-based organization
    - Search and filtering
    - Import/Export capabilities
    - Statistics and analytics
    """
    
    # Supported languages with their file extensions
    LANGUAGE_EXTENSIONS = {
        "python": [".py", ".pyw"],
        "javascript": [".js", ".mjs", ".cjs"],
        "typescript": [".ts", ".tsx"],
        "java": [".java"],
        "go": [".go"],
        "rust": [".rs"],
        "c": [".c", ".h"],
        "cpp": [".cpp", ".hpp", ".cc", ".hh"],
        "csharp": [".cs"],
        "ruby": [".rb"],
        "php": [".php"],
        "swift": [".swift"],
        "kotlin": [".kt", ".kts"],
        "scala": [".scala"],
        "html": [".html", ".htm"],
        "css": [".css", ".scss", ".sass", ".less"],
        "sql": [".sql"],
        "shell": [".sh", ".bash", ".zsh"],
        "powershell": [".ps1", ".psm1"],
        "yaml": [".yaml", ".yml"],
        "json": [".json"],
        "xml": [".xml"],
        "markdown": [".md", ".markdown"],
        "dockerfile": ["Dockerfile"],
        "vue": [".vue"],
        "react": [".jsx"],
        "svelte": [".svelte"],
    }
    
    def __init__(self, storage_path: Optional[str] = None):
        """
        Initialize CodeVault
        
        Args:
            storage_path: Path to store snippet data. Defaults to ~/.codevault/
        """
        if storage_path:
            self.storage_path = Path(storage_path)
        else:
            self.storage_path = Path.home() / ".codevault"
        
        self.storage_path.mkdir(parents=True, exist_ok=True)
        self.snippets_file = self.storage_path / "snippets.json"
        self.config_file = self.storage_path / "config.json"
        
        self._snippets: Dict[str, Snippet] = {}
        self._tags: Set[str] = set()
        self._folders: Set[str] = {"default"}
        self._language_stats: Dict[str, int] = {}
        
        self._load_snippets()
        self._load_config()
    
    def _load_snippets(self):
        """Load snippets from storage"""
        if self.snippets_file.exists():
            try:
                with open(self.snippets_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for item in data.get("snippets", []):
                        snippet = Snippet.from_dict(item)
                        self._snippets[snippet.id] = snippet
                        self._tags.update(snippet.tags)
                        self._folders.add(snippet.folder)
                        self._language_stats[snippet.language] = \
                            self._language_stats.get(snippet.language, 0) + 1
            except (json.JSONDecodeError, KeyError):
                self._snippets = {}
    
    def _load_config(self):
        """Load configuration"""
        if self.config_file.exists():
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    self.config = json.load(f)
            except (json.JSONDecodeError, KeyError):
                self.config = self._default_config()
        else:
            self.config = self._default_config()
    
    def _default_config(self) -> Dict[str, Any]:
        """Get default configuration"""
        return {
            "version": "1.0.0",
            "theme": "dark",
            "default_language": "python",
            "max_preview_lines": 5,
            "auto_backup": True,
            "backup_interval_hours": 24,
            "recent_snippets_count": 10,
        }
    
    def _save_snippets(self):
        """Save snippets to storage"""
        data = {
            "version": "1.0.0",
            "snippets": [s.to_dict() for s in self._snippets.values()],
            "updated_at": datetime.now().isoformat(),
        }
        with open(self.snippets_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def _save_config(self):
        """Save configuration"""
        with open(self.config_file, "w", encoding="utf-8") as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    # ==================== CRUD Operations ====================
    
    def add_snippet(
        self,
        title: str,
        code: str,
        language: str,
        description: str = "",
        tags: Optional[List[str]] = None,
        folder: str = "default",
        source: str = "",
    ) -> Snippet:
        """
        Add a new code snippet
        
        Args:
            title: Snippet title
            code: Code content
            language: Programming language
            description: Optional description
            tags: Optional list of tags
            folder: Folder to organize snippet
            source: Source URL or reference
            
        Returns:
            Created Snippet object
        """
        snippet = Snippet(
            id="",
            title=title,
            code=code,
            language=language.lower(),
            description=description,
            tags=tags or [],
            folder=folder,
            source=source,
        )
        
        self._snippets[snippet.id] = snippet
        self._tags.update(snippet.tags)
        self._folders.add(snippet.folder)
        self._language_stats[snippet.language] = \
            self._language_stats.get(snippet.language, 0) + 1
        
        self._save_snippets()
        return snippet
    
    def get_snippet(self, snippet_id: str) -> Optional[Snippet]:
        """Get snippet by ID"""
        return self._snippets.get(snippet_id)
    
    def update_snippet(
        self,
        snippet_id: str,
        **kwargs
    ) -> Optional[Snippet]:
        """
        Update snippet fields
        
        Args:
            snippet_id: Snippet ID
            **kwargs: Fields to update
            
        Returns:
            Updated Snippet or None if not found
        """
        snippet = self._snippets.get(snippet_id)
        if not snippet:
            return None
        
        # Handle language change
        if "language" in kwargs:
            old_lang = snippet.language
            new_lang = kwargs["language"].lower()
            if old_lang != new_lang:
                self._language_stats[old_lang] = max(0, 
                    self._language_stats.get(old_lang, 1) - 1)
                self._language_stats[new_lang] = \
                    self._language_stats.get(new_lang, 0) + 1
        
        # Handle tags change
        if "tags" in kwargs:
            new_tags = [t.lower().strip() for t in kwargs["tags"] if t.strip()]
            self._tags.update(new_tags)
        
        # Handle folder change
        if "folder" in kwargs:
            self._folders.add(kwargs["folder"])
        
        # Update fields
        for key, value in kwargs.items():
            if hasattr(snippet, key):
                setattr(snippet, key, value)
        
        snippet.update_timestamp()
        self._save_snippets()
        return snippet
    
    def delete_snippet(self, snippet_id: str) -> bool:
        """Delete snippet by ID"""
        if snippet_id not in self._snippets:
            return False
        
        snippet = self._snippets[snippet_id]
        self._language_stats[snippet.language] = max(0,
            self._language_stats.get(snippet.language, 1) - 1)
        
        del self._snippets[snippet_id]
        self._save_snippets()
        return True
    
    # ==================== Search & Filter ====================
    
    def search(
        self,
        query: str = "",
        language: Optional[str] = None,
        tags: Optional[List[str]] = None,
        folder: Optional[str] = None,
        favorite_only: bool = False,
    ) -> List[Snippet]:
        """
        Search snippets with multiple filters
        
        Args:
            query: Search query (searches title, description, code, tags)
            language: Filter by language
            tags: Filter by tags (AND logic)
            folder: Filter by folder
            favorite_only: Only return favorites
            
        Returns:
            List of matching snippets
        """
        results = list(self._snippets.values())
        
        # Filter by query
        if query:
            query_lower = query.lower()
            results = [
                s for s in results
                if s.matches_query(query)
            ]
        
        # Filter by language
        if language:
            language = language.lower()
            results = [s for s in results if s.language == language]
        
        # Filter by tags
        if tags:
            tags_lower = {t.lower() for t in tags}
            results = [
                s for s in results
                if tags_lower.issubset(set(s.tags))
            ]
        
        # Filter by folder
        if folder:
            results = [s for s in results if s.folder == folder]
        
        # Filter favorites
        if favorite_only:
            results = [s for s in results if s.favorite]
        
        # Sort by usage count and update time
        results.sort(key=lambda s: (s.usage_count, s.updated_at), reverse=True)
        return results
    
    def get_recent(self, limit: int = 10) -> List[Snippet]:
        """Get recently used snippets"""
        snippets = list(self._snippets.values())
        snippets.sort(key=lambda s: s.updated_at, reverse=True)
        return snippets[:limit]
    
    def get_most_used(self, limit: int = 10) -> List[Snippet]:
        """Get most frequently used snippets"""
        snippets = list(self._snippets.values())
        snippets.sort(key=lambda s: s.usage_count, reverse=True)
        return snippets[:limit]
    
    def get_favorites(self) -> List[Snippet]:
        """Get all favorite snippets"""
        return [s for s in self._snippets.values() if s.favorite]
    
    # ==================== Organization ====================
    
    def get_all_tags(self) -> List[str]:
        """Get all unique tags"""
        return sorted(self._tags)
    
    def get_all_folders(self) -> List[str]:
        """Get all folders"""
        return sorted(self._folders)
    
    def get_all_languages(self) -> List[str]:
        """Get all languages with snippets"""
        return sorted([
            lang for lang, count in self._language_stats.items() 
            if count > 0
        ])
    
    def get_snippets_by_tag(self, tag: str) -> List[Snippet]:
        """Get all snippets with a specific tag"""
        tag = tag.lower()
        return [s for s in self._snippets.values() if tag in s.tags]
    
    def get_snippets_by_folder(self, folder: str) -> List[Snippet]:
        """Get all snippets in a folder"""
        return [s for s in self._snippets.values() if s.folder == folder]
    
    def get_snippets_by_language(self, language: str) -> List[Snippet]:
        """Get all snippets in a language"""
        language = language.lower()
        return [s for s in self._snippets.values() if s.language == language]
    
    # ==================== Statistics ====================
    
    def get_stats(self) -> Dict[str, Any]:
        """Get vault statistics"""
        return {
            "total_snippets": len(self._snippets),
            "total_tags": len(self._tags),
            "total_folders": len(self._folders),
            "languages": dict(self._language_stats),
            "favorites": len(self.get_favorites()),
            "most_used": [
                {"title": s.title, "count": s.usage_count}
                for s in self.get_most_used(5)
            ],
        }
    
    # ==================== Import/Export ====================
    
    def export_json(self, filepath: str) -> bool:
        """Export all snippets to JSON file"""
        try:
            data = {
                "version": "1.0.0",
                "exported_at": datetime.now().isoformat(),
                "snippets": [s.to_dict() for s in self._snippets.values()],
            }
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception:
            return False
    
    def import_json(self, filepath: str, merge: bool = True) -> int:
        """
        Import snippets from JSON file
        
        Args:
            filepath: Path to JSON file
            merge: If True, merge with existing; if False, replace
            
        Returns:
            Number of snippets imported
        """
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            if not merge:
                self._snippets.clear()
                self._tags.clear()
                self._folders.clear()
                self._folders.add("default")
                self._language_stats.clear()
            
            imported = 0
            for item in data.get("snippets", []):
                snippet = Snippet.from_dict(item)
                # Generate new ID to avoid conflicts
                snippet.id = snippet._generate_id()
                self._snippets[snippet.id] = snippet
                self._tags.update(snippet.tags)
                self._folders.add(snippet.folder)
                self._language_stats[snippet.language] = \
                    self._language_stats.get(snippet.language, 0) + 1
                imported += 1
            
            self._save_snippets()
            return imported
        except Exception:
            return 0
    
    def export_markdown(self, filepath: str) -> bool:
        """Export all snippets to Markdown file"""
        try:
            lines = [
                "# CodeVault Snippets",
                f"\nExported: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
                f"Total: {len(self._snippets)} snippets\n",
            ]
            
            # Group by language
            by_language: Dict[str, List[Snippet]] = {}
            for snippet in self._snippets.values():
                by_language.setdefault(snippet.language, []).append(snippet)
            
            for language in sorted(by_language.keys()):
                lines.append(f"\n## {language.upper()}\n")
                for snippet in by_language[language]:
                    lines.append(f"### {snippet.title}\n")
                    if snippet.description:
                        lines.append(f"{snippet.description}\n")
                    if snippet.tags:
                        lines.append(f"Tags: {', '.join(snippet.tags)}\n")
                    lines.append(f"```{snippet.language}")
                    lines.append(snippet.code)
                    lines.append("```\n")
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write("\n".join(lines))
            return True
        except Exception:
            return False
    
    # ==================== Utilities ====================
    
    def detect_language(self, filename: str) -> str:
        """Detect language from filename extension"""
        ext = Path(filename).suffix.lower()
        name = Path(filename).name
        
        for language, extensions in self.LANGUAGE_EXTENSIONS.items():
            if ext in extensions or name in extensions:
                return language
        return "text"
    
    def copy_to_clipboard(self, snippet_id: str) -> bool:
        """Copy snippet code to clipboard"""
        snippet = self._snippets.get(snippet_id)
        if not snippet:
            return False
        
        try:
            # Try different clipboard methods
            import subprocess
            
            # Try pbcopy (macOS)
            try:
                subprocess.run(
                    ["pbcopy"],
                    input=snippet.code.encode(),
                    check=True,
                )
                snippet.increment_usage()
                self._save_snippets()
                return True
            except (subprocess.SubprocessError, FileNotFoundError):
                pass
            
            # Try xclip (Linux)
            try:
                subprocess.run(
                    ["xclip", "-selection", "clipboard"],
                    input=snippet.code.encode(),
                    check=True,
                )
                snippet.increment_usage()
                self._save_snippets()
                return True
            except (subprocess.SubprocessError, FileNotFoundError):
                pass
            
            # Try xsel (Linux)
            try:
                subprocess.run(
                    ["xsel", "--clipboard", "--input"],
                    input=snippet.code.encode(),
                    check=True,
                )
                snippet.increment_usage()
                self._save_snippets()
                return True
            except (subprocess.SubprocessError, FileNotFoundError):
                pass
            
            # Try clip (Windows)
            try:
                subprocess.run(
                    ["clip"],
                    input=snippet.code.encode(),
                    check=True,
                    shell=True,
                )
                snippet.increment_usage()
                self._save_snippets()
                return True
            except (subprocess.SubprocessError, FileNotFoundError):
                pass
            
            return False
        except Exception:
            return False
    
    def clear_all(self):
        """Clear all snippets (use with caution!)"""
        self._snippets.clear()
        self._tags.clear()
        self._folders.clear()
        self._folders.add("default")
        self._language_stats.clear()
        self._save_snippets()
    
    @property
    def count(self) -> int:
        """Total number of snippets"""
        return len(self._snippets)
    
    def __len__(self) -> int:
        return len(self._snippets)
    
    def __iter__(self):
        return iter(self._snippets.values())
    
    def __contains__(self, snippet_id: str) -> bool:
        return snippet_id in self._snippets
