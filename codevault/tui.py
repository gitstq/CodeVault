"""
CodeVault TUI Module - Terminal User Interface
"""

import sys
import os
from typing import Optional, List, Dict, Any, Callable, TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from .core import CodeVault


class Colors:
    """ANSI color codes for terminal output"""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    
    # Foreground colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    
    # Bright foreground colors
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"
    
    # Background colors
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


class Theme:
    """Theme configuration for TUI"""
    
    def __init__(self, name: str = "dark"):
        self.name = name
        self._apply_theme(name)
    
    def _apply_theme(self, name: str):
        """Apply theme colors"""
        if name == "dark":
            self.primary = Colors.CYAN
            self.secondary = Colors.MAGENTA
            self.accent = Colors.YELLOW
            self.success = Colors.GREEN
            self.error = Colors.RED
            self.warning = Colors.YELLOW
            self.text = Colors.WHITE
            self.dim = Colors.DIM
            self.highlight = Colors.BRIGHT_CYAN
        elif name == "light":
            self.primary = Colors.BLUE
            self.secondary = Colors.MAGENTA
            self.accent = Colors.YELLOW
            self.success = Colors.GREEN
            self.error = Colors.RED
            self.warning = Colors.YELLOW
            self.text = Colors.BLACK
            self.dim = Colors.DIM
            self.highlight = Colors.BRIGHT_BLUE
        else:
            # Default
            self.primary = Colors.CYAN
            self.secondary = Colors.MAGENTA
            self.accent = Colors.YELLOW
            self.success = Colors.GREEN
            self.error = Colors.RED
            self.warning = Colors.YELLOW
            self.text = Colors.WHITE
            self.dim = Colors.DIM
            self.highlight = Colors.BRIGHT_CYAN


class TerminalUI:
    """
    Terminal User Interface for CodeVault
    
    Provides a rich terminal interface with:
    - Colorful output
    - Interactive menus
    - Progress indicators
    - Tables and lists
    - Input handling
    """
    
    def __init__(self, theme: str = "dark"):
        self.theme = Theme(theme)
        self._terminal_width = self._get_terminal_width()
    
    def _get_terminal_width(self) -> int:
        """Get terminal width"""
        try:
            return os.get_terminal_size().columns
        except Exception:
            return 80
    
    def clear(self):
        """Clear terminal screen"""
        os.system("cls" if os.name == "nt" else "clear")
    
    def print(self, text: str = "", end: str = "\n"):
        """Print text to terminal"""
        print(text, end=end)
    
    def print_header(self, title: str, subtitle: str = ""):
        """Print a styled header"""
        width = self._terminal_width
        border = "═" * (width - 4)
        
        print(f"\n{self.theme.primary}╔{border}╗{Colors.RESET}")
        print(f"{self.theme.primary}║{Colors.RESET}  {self.theme.highlight}{title.center(width - 8)}{Colors.RESET}  {self.theme.primary}║{Colors.RESET}")
        
        if subtitle:
            print(f"{self.theme.primary}║{Colors.RESET}  {self.theme.dim}{subtitle.center(width - 8)}{Colors.RESET}  {self.theme.primary}║{Colors.RESET}")
        
        print(f"{self.theme.primary}╚{border}╝{Colors.RESET}\n")
    
    def print_section(self, title: str):
        """Print a section header"""
        print(f"\n{self.theme.primary}┌─ {self.theme.highlight}{title}{Colors.RESET}")
        print(f"{self.theme.primary}│{Colors.RESET}")
    
    def print_item(
        self,
        label: str,
        value: str = "",
        indent: int = 0,
        color: Optional[str] = None,
    ):
        """Print a labeled item"""
        indent_str = "  " * indent
        color = color or self.theme.text
        
        if value:
            print(f"{indent_str}{self.theme.dim}{label}:{Colors.RESET} {color}{value}{Colors.RESET}")
        else:
            print(f"{indent_str}{color}{label}{Colors.RESET}")
    
    def print_snippet_card(
        self,
        snippet: Dict[str, Any],
        index: int = 0,
        show_code: bool = False,
        max_code_lines: int = 5,
    ):
        """Print a snippet card"""
        width = min(self._terminal_width, 80)
        
        # Title line
        title = snippet.get("title", "Untitled")
        language = snippet.get("language", "text")
        favorite = "★" if snippet.get("favorite") else ""
        
        print(f"\n{self.theme.primary}┌{'─' * (width - 4)}┐{Colors.RESET}")
        print(f"{self.theme.primary}│{Colors.RESET} {self.theme.highlight}{index + 1}.{Colors.RESET} {title} {self.theme.dim}[{language}]{Colors.RESET} {self.theme.accent}{favorite}{Colors.RESET}")
        
        # Description
        description = snippet.get("description", "")
        if description:
            desc_lines = self._wrap_text(description, width - 6)
            for line in desc_lines[:2]:
                print(f"{self.theme.primary}│{Colors.RESET} {self.theme.dim}{line}{Colors.RESET}")
        
        # Tags
        tags = snippet.get("tags", [])
        if tags:
            tags_str = " ".join(f"#{t}" for t in tags[:5])
            print(f"{self.theme.primary}│{Colors.RESET} {self.theme.secondary}{tags_str}{Colors.RESET}")
        
        # Code preview
        if show_code:
            code = snippet.get("code", "")
            code_lines = code.strip().split("\n")[:max_code_lines]
            print(f"{self.theme.primary}│{Colors.RESET}")
            for line in code_lines:
                truncated = line[:width - 8] if len(line) > width - 8 else line
                print(f"{self.theme.primary}│{Colors.RESET}   {self.theme.dim}{truncated}{Colors.RESET}")
            if len(code.strip().split("\n")) > max_code_lines:
                print(f"{self.theme.primary}│{Colors.RESET}   {self.theme.dim}...{Colors.RESET}")
        
        # Footer
        usage = snippet.get("usage_count", 0)
        updated = snippet.get("updated_at", "")[:10]
        print(f"{self.theme.primary}│{Colors.RESET} {self.theme.dim}Used: {usage}x | Updated: {updated}{Colors.RESET}")
        print(f"{self.theme.primary}└{'─' * (width - 4)}┘{Colors.RESET}")
    
    def _wrap_text(self, text: str, width: int) -> List[str]:
        """Wrap text to specified width"""
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            if len(current_line) + len(word) + 1 <= width:
                current_line += (" " + word) if current_line else word
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        return lines
    
    def print_table(
        self,
        headers: List[str],
        rows: List[List[str]],
        widths: Optional[List[int]] = None,
    ):
        """Print a formatted table"""
        if not rows:
            return
        
        # Calculate column widths
        if widths is None:
            widths = [
                max(len(str(row[i])) if i < len(row) else 0 for row in [headers] + rows)
                for i in range(len(headers))
            ]
        
        # Print header
        header_row = " │ ".join(
            f"{self.theme.highlight}{h:<{w}}{Colors.RESET}"
            for h, w in zip(headers, widths)
        )
        print(f"  {header_row}")
        
        # Print separator
        separator = "─┼─".join("─" * w for w in widths)
        print(f"  {self.theme.dim}{separator}{Colors.RESET}")
        
        # Print rows
        for row in rows:
            row_str = " │ ".join(
                f"{str(row[i]) if i < len(row) else '':<{w}}"
                for i, w in enumerate(widths)
            )
            print(f"  {row_str}")
    
    def print_stats(self, stats: Dict[str, Any]):
        """Print statistics panel"""
        print(f"\n{self.theme.primary}╔══════════════════════════════════════╗{Colors.RESET}")
        print(f"{self.theme.primary}║{Colors.RESET}        {self.theme.highlight}📊 CodeVault Statistics{Colors.RESET}        {self.theme.primary}║{Colors.RESET}")
        print(f"{self.theme.primary}╠══════════════════════════════════════╣{Colors.RESET}")
        print(f"{self.theme.primary}║{Colors.RESET}  Total Snippets: {self.theme.success}{stats.get('total_snippets', 0):>6}{Colors.RESET}            {self.theme.primary}║{Colors.RESET}")
        print(f"{self.theme.primary}║{Colors.RESET}  Total Tags:     {self.theme.success}{stats.get('total_tags', 0):>6}{Colors.RESET}            {self.theme.primary}║{Colors.RESET}")
        print(f"{self.theme.primary}║{Colors.RESET}  Folders:        {self.theme.success}{stats.get('total_folders', 0):>6}{Colors.RESET}            {self.theme.primary}║{Colors.RESET}")
        print(f"{self.theme.primary}║{Colors.RESET}  Favorites:      {self.theme.accent}{stats.get('favorites', 0):>6}{Colors.RESET}            {self.theme.primary}║{Colors.RESET}")
        print(f"{self.theme.primary}╚══════════════════════════════════════╝{Colors.RESET}")
        
        # Language distribution
        languages = stats.get("languages", {})
        if languages:
            print(f"\n{self.theme.secondary}Languages:{Colors.RESET}")
            for lang, count in sorted(languages.items(), key=lambda x: x[1], reverse=True)[:5]:
                bar = "█" * min(count, 20)
                print(f"  {lang:<12} {self.theme.primary}{bar}{Colors.RESET} {count}")
    
    def print_success(self, message: str):
        """Print success message"""
        print(f"{self.theme.success}✓{Colors.RESET} {message}")
    
    def print_error(self, message: str):
        """Print error message"""
        print(f"{self.theme.error}✗{Colors.RESET} {message}")
    
    def print_warning(self, message: str):
        """Print warning message"""
        print(f"{self.theme.warning}⚠{Colors.RESET} {message}")
    
    def print_info(self, message: str):
        """Print info message"""
        print(f"{self.theme.primary}ℹ{Colors.RESET} {message}")
    
    def input(
        self,
        prompt: str,
        default: str = "",
        color: Optional[str] = None,
    ) -> str:
        """Get user input"""
        color = color or self.theme.highlight
        default_hint = f" [{default}]" if default else ""
        
        try:
            value = input(f"{color}{prompt}{default_hint}: {Colors.RESET}")
            return value if value else default
        except KeyboardInterrupt:
            print()
            return ""
    
    def confirm(self, prompt: str, default: bool = False) -> bool:
        """Get yes/no confirmation"""
        default_hint = "Y/n" if default else "y/N"
        
        try:
            value = input(f"{self.theme.highlight}{prompt} [{default_hint}]: {Colors.RESET}")
            value = value.lower().strip()
            
            if not value:
                return default
            
            return value in ("y", "yes", "true", "1")
        except KeyboardInterrupt:
            print()
            return False
    
    def select(
        self,
        prompt: str,
        options: List[str],
        default: int = 0,
    ) -> int:
        """Select from a list of options"""
        print(f"\n{self.theme.highlight}{prompt}{Colors.RESET}\n")
        
        for i, option in enumerate(options):
            marker = f"{self.theme.accent}→{Colors.RESET}" if i == default else " "
            print(f"  {marker} {i + 1}. {option}")
        
        print()
        
        try:
            value = input(f"{self.theme.highlight}Select [1-{len(options)}]: {Colors.RESET}")
            
            if not value:
                return default
            
            index = int(value) - 1
            if 0 <= index < len(options):
                return index
            
            return default
        except (ValueError, KeyboardInterrupt):
            return default
    
    def show_menu(
        self,
        title: str,
        options: List[Dict[str, Any]],
    ) -> Optional[str]:
        """
        Show interactive menu
        
        Args:
            title: Menu title
            options: List of option dicts with 'key', 'label', 'description'
            
        Returns:
            Selected option key or None
        """
        self.print_section(title)
        
        for opt in options:
            key = opt.get("key", "")
            label = opt.get("label", "")
            desc = opt.get("description", "")
            
            print(f"  {self.theme.highlight}[{key}]{Colors.RESET} {label}")
            if desc:
                print(f"         {self.theme.dim}{desc}{Colors.RESET}")
        
        print()
        
        try:
            value = input(f"{self.theme.highlight}Choice: {Colors.RESET}").strip().lower()
            
            for opt in options:
                if opt.get("key", "").lower() == value:
                    return opt.get("key")
            
            return None
        except KeyboardInterrupt:
            return None
    
    def show_progress(self, message: str, current: int, total: int):
        """Show progress indicator"""
        percent = (current / total) * 100 if total > 0 else 0
        bar_width = 30
        filled = int(bar_width * current / total) if total > 0 else 0
        
        bar = f"{'█' * filled}{'░' * (bar_width - filled)}"
        print(f"\r{self.theme.primary}{bar}{Colors.RESET} {percent:5.1f}% {message}", end="")
        
        if current >= total:
            print()
    
    def show_spinner(self, message: str, done: bool = False):
        """Show spinner animation"""
        spinner_chars = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
        
        if done:
            print(f"\r{self.theme.success}✓{Colors.RESET} {message}  ")
        else:
            import time
            idx = int(time.time() * 10) % len(spinner_chars)
            print(f"\r{self.theme.primary}{spinner_chars[idx]}{Colors.RESET} {message}", end="")


def run_tui():
    """Run the interactive TUI application"""
    from .core import CodeVault
    
    ui = TerminalUI()
    vault = CodeVault()
    
    ui.clear()
    ui.print_header(
        "CodeVault",
        "Lightweight Terminal Code Snippet Manager"
    )
    
    # Main menu loop
    while True:
        options = [
            {"key": "l", "label": "List Snippets", "description": "Browse all code snippets"},
            {"key": "s", "label": "Search", "description": "Search snippets by query"},
            {"key": "a", "label": "Add Snippet", "description": "Create a new snippet"},
            {"key": "t", "label": "Tags", "description": "Browse by tags"},
            {"key": "f", "label": "Favorites", "description": "View favorite snippets"},
            {"key": "i", "label": "Import/Export", "description": "Import or export snippets"},
            {"key": "x", "label": "Statistics", "description": "View vault statistics"},
            {"key": "q", "label": "Quit", "description": "Exit CodeVault"},
        ]
        
        choice = ui.show_menu("Main Menu", options)
        
        if choice == "q" or choice is None:
            ui.print_info("Goodbye! 👋")
            break
        elif choice == "l":
            _list_snippets(ui, vault)
        elif choice == "s":
            _search_snippets(ui, vault)
        elif choice == "a":
            _add_snippet(ui, vault)
        elif choice == "t":
            _browse_tags(ui, vault)
        elif choice == "f":
            _show_favorites(ui, vault)
        elif choice == "i":
            _import_export(ui, vault)
        elif choice == "x":
            _show_stats(ui, vault)


def _list_snippets(ui: TerminalUI, vault: "CodeVault"):
    """List all snippets"""
    snippets = list(vault)
    
    if not snippets:
        ui.print_warning("No snippets found. Add some with 'a'!")
        return
    
    ui.print_section(f"All Snippets ({len(snippets)})")
    
    for i, snippet in enumerate(snippets[:20]):
        ui.print_snippet_card(snippet.to_dict(), i)
    
    if len(snippets) > 20:
        ui.print_info(f"... and {len(snippets) - 20} more")
    
    input(f"\n{ui.theme.dim}Press Enter to continue...{Colors.RESET}")


def _search_snippets(ui: TerminalUI, vault: "CodeVault"):
    """Search snippets"""
    query = ui.input("Search query")
    
    if not query:
        return
    
    results = vault.search(query)
    
    if not results:
        ui.print_warning(f"No results for '{query}'")
        return
    
    ui.print_section(f"Results for '{query}' ({len(results)})")
    
    for i, snippet in enumerate(results[:10]):
        ui.print_snippet_card(snippet.to_dict(), i)
    
    input(f"\n{ui.theme.dim}Press Enter to continue...{Colors.RESET}")


def _add_snippet(ui: TerminalUI, vault: "CodeVault"):
    """Add a new snippet"""
    ui.print_section("Add New Snippet")
    
    title = ui.input("Title")
    if not title:
        ui.print_error("Title is required")
        return
    
    language = ui.input("Language", "python")
    
    print(f"\n{ui.theme.highlight}Enter code (Ctrl+D or empty line to finish):{Colors.RESET}")
    code_lines = []
    try:
        while True:
            line = input()
            if not line:
                break
            code_lines.append(line)
    except EOFError:
        pass
    
    code = "\n".join(code_lines)
    
    description = ui.input("Description")
    tags_str = ui.input("Tags (comma-separated)")
    tags = [t.strip() for t in tags_str.split(",") if t.strip()]
    
    snippet = vault.add_snippet(
        title=title,
        code=code,
        language=language,
        description=description,
        tags=tags,
    )
    
    ui.print_success(f"Created snippet: {snippet.id}")


def _browse_tags(ui: TerminalUI, vault: "CodeVault"):
    """Browse snippets by tags"""
    tags = vault.get_all_tags()
    
    if not tags:
        ui.print_warning("No tags found")
        return
    
    ui.print_section("Browse by Tags")
    
    for i, tag in enumerate(tags[:20]):
        count = len(vault.get_snippets_by_tag(tag))
        print(f"  {ui.theme.secondary}#{tag}{Colors.RESET} ({count} snippets)")
    
    tag = ui.input("\nSelect tag")
    
    if tag:
        snippets = vault.get_snippets_by_tag(tag)
        for i, snippet in enumerate(snippets[:10]):
            ui.print_snippet_card(snippet.to_dict(), i)


def _show_favorites(ui: TerminalUI, vault: "CodeVault"):
    """Show favorite snippets"""
    favorites = vault.get_favorites()
    
    if not favorites:
        ui.print_warning("No favorites yet. Mark snippets as favorite!")
        return
    
    ui.print_section(f"Favorites ({len(favorites)})")
    
    for i, snippet in enumerate(favorites):
        ui.print_snippet_card(snippet.to_dict(), i)
    
    input(f"\n{ui.theme.dim}Press Enter to continue...{Colors.RESET}")


def _import_export(ui: TerminalUI, vault: "CodeVault"):
    """Import/Export menu"""
    options = [
        {"key": "e", "label": "Export to JSON", "description": "Export all snippets"},
        {"key": "m", "label": "Export to Markdown", "description": "Export as Markdown file"},
        {"key": "i", "label": "Import from JSON", "description": "Import snippets from file"},
        {"key": "b", "label": "Create Backup", "description": "Create a backup"},
    ]
    
    choice = ui.show_menu("Import/Export", options)
    
    if choice == "e":
        filepath = ui.input("Output file", "codevault_export.json")
        if vault.export_json(filepath):
            ui.print_success(f"Exported to {filepath}")
        else:
            ui.print_error("Export failed")
    
    elif choice == "m":
        filepath = ui.input("Output file", "codevault_export.md")
        if vault.export_markdown(filepath):
            ui.print_success(f"Exported to {filepath}")
        else:
            ui.print_error("Export failed")
    
    elif choice == "i":
        filepath = ui.input("Input file")
        count = vault.import_json(filepath)
        if count > 0:
            ui.print_success(f"Imported {count} snippets")
        else:
            ui.print_error("Import failed")
    
    elif choice == "b":
        from .storage import StorageEngine
        storage = StorageEngine()
        backup_path = storage.create_backup()
        if backup_path:
            ui.print_success(f"Backup created: {backup_path}")
        else:
            ui.print_error("Backup failed")


def _show_stats(ui: TerminalUI, vault: "CodeVault"):
    """Show vault statistics"""
    stats = vault.get_stats()
    ui.print_stats(stats)
    input(f"\n{ui.theme.dim}Press Enter to continue...{Colors.RESET}")
