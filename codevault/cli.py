#!/usr/bin/env python3
"""
CodeVault CLI - Command Line Interface Entry Point

Lightweight Terminal Code Snippet Intelligent Management Engine
轻量级终端代码片段智能管理引擎
"""

import argparse
import sys
import os
from typing import Optional

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from codevault.core import CodeVault, Snippet
from codevault.tui import TerminalUI, Colors, run_tui
from codevault.storage import StorageEngine


def create_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser"""
    parser = argparse.ArgumentParser(
        prog="codevault",
        description="📦 CodeVault - Lightweight Terminal Code Snippet Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  codevault                    Launch interactive TUI
  codevault add                Add a new snippet interactively
  codevault list               List all snippets
  codevault search "async"     Search for snippets
  codevault show <id>          Show snippet details
  codevault copy <id>          Copy snippet to clipboard
  codevault export json        Export to JSON file
  codevault import file.json   Import from JSON file
  codevault stats              Show statistics
        """,
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new snippet")
    add_parser.add_argument("-t", "--title", required=True, help="Snippet title")
    add_parser.add_argument("-l", "--language", default="python", help="Programming language")
    add_parser.add_argument("-d", "--description", default="", help="Description")
    add_parser.add_argument("--tags", default="", help="Comma-separated tags")
    add_parser.add_argument("-f", "--file", help="Read code from file")
    add_parser.add_argument("-c", "--code", help="Code content directly")
    
    # List command
    list_parser = subparsers.add_parser("list", help="List snippets")
    list_parser.add_argument("-l", "--language", help="Filter by language")
    list_parser.add_argument("-t", "--tag", help="Filter by tag")
    list_parser.add_argument("-f", "--folder", help="Filter by folder")
    list_parser.add_argument("--json", action="store_true", help="Output as JSON")
    list_parser.add_argument("-n", "--limit", type=int, default=20, help="Limit results")
    
    # Search command
    search_parser = subparsers.add_parser("search", help="Search snippets")
    search_parser.add_argument("query", help="Search query")
    search_parser.add_argument("-l", "--language", help="Filter by language")
    search_parser.add_argument("-t", "--tag", action="append", help="Filter by tag")
    search_parser.add_argument("--json", action="store_true", help="Output as JSON")
    search_parser.add_argument("-n", "--limit", type=int, default=20, help="Limit results")
    
    # Show command
    show_parser = subparsers.add_parser("show", help="Show snippet details")
    show_parser.add_argument("id", help="Snippet ID or partial ID")
    show_parser.add_argument("-c", "--code", action="store_true", help="Show full code")
    
    # Copy command
    copy_parser = subparsers.add_parser("copy", help="Copy snippet to clipboard")
    copy_parser.add_argument("id", help="Snippet ID or partial ID")
    
    # Edit command
    edit_parser = subparsers.add_parser("edit", help="Edit a snippet")
    edit_parser.add_argument("id", help="Snippet ID")
    edit_parser.add_argument("-t", "--title", help="New title")
    edit_parser.add_argument("-l", "--language", help="New language")
    edit_parser.add_argument("-d", "--description", help="New description")
    edit_parser.add_argument("--tags", help="New comma-separated tags")
    edit_parser.add_argument("--add-tags", help="Tags to add")
    edit_parser.add_argument("--remove-tags", help="Tags to remove")
    
    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a snippet")
    delete_parser.add_argument("id", help="Snippet ID")
    delete_parser.add_argument("-f", "--force", action="store_true", help="Skip confirmation")
    
    # Favorite command
    fav_parser = subparsers.add_parser("fav", help="Toggle favorite status")
    fav_parser.add_argument("id", help="Snippet ID")
    
    # Tags command
    tags_parser = subparsers.add_parser("tags", help="List all tags")
    tags_parser.add_argument("-s", "--sort", choices=["name", "count"], default="name", help="Sort by")
    
    # Languages command
    subparsers.add_parser("languages", help="List all languages")
    
    # Export command
    export_parser = subparsers.add_parser("export", help="Export snippets")
    export_parser.add_argument("format", choices=["json", "markdown", "md"], help="Export format")
    export_parser.add_argument("-o", "--output", help="Output file path")
    
    # Import command
    import_parser = subparsers.add_parser("import", help="Import snippets")
    import_parser.add_argument("file", help="Input file path")
    import_parser.add_argument("--merge", action="store_true", default=True, help="Merge with existing")
    import_parser.add_argument("--replace", action="store_true", help="Replace existing")
    
    # Stats command
    subparsers.add_parser("stats", help="Show statistics")
    
    # Backup command
    backup_parser = subparsers.add_parser("backup", help="Backup management")
    backup_parser.add_argument("--create", action="store_true", help="Create backup")
    backup_parser.add_argument("--list", action="store_true", help="List backups")
    backup_parser.add_argument("--restore", metavar="FILE", help="Restore from backup")
    backup_parser.add_argument("--cleanup", action="store_true", help="Clean old backups")
    
    # Config command
    config_parser = subparsers.add_parser("config", help="Configuration")
    config_parser.add_argument("--path", action="store_true", help="Show config path")
    config_parser.add_argument("--set", nargs=2, metavar=("KEY", "VALUE"), help="Set config value")
    
    return parser


def find_snippet(vault: CodeVault, partial_id: str) -> Optional[Snippet]:
    """Find snippet by partial ID match"""
    # Try exact match first
    snippet = vault.get_snippet(partial_id)
    if snippet:
        return snippet
    
    # Try partial match
    for snippet in vault:
        if snippet.id.startswith(partial_id):
            return snippet
    
    return None


def cmd_add(args, vault: CodeVault, ui: TerminalUI):
    """Add a new snippet"""
    # Get code content
    code = ""
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                code = f.read()
        except Exception as e:
            ui.print_error(f"Failed to read file: {e}")
            return 1
    elif args.code:
        code = args.code
    else:
        # Read from stdin
        ui.print_info("Enter code (Ctrl+D to finish):")
        lines = []
        try:
            for line in sys.stdin:
                lines.append(line)
        except KeyboardInterrupt:
            pass
        code = "".join(lines)
    
    if not code.strip():
        ui.print_error("No code provided")
        return 1
    
    # Parse tags
    tags = [t.strip() for t in args.tags.split(",") if t.strip()]
    
    # Create snippet
    snippet = vault.add_snippet(
        title=args.title,
        code=code,
        language=args.language,
        description=args.description,
        tags=tags,
    )
    
    ui.print_success(f"Created snippet: {snippet.id}")
    print(f"  Title: {snippet.title}")
    print(f"  Language: {snippet.language}")
    print(f"  Tags: {', '.join(snippet.tags) if snippet.tags else 'none'}")
    return 0


def cmd_list(args, vault: CodeVault, ui: TerminalUI):
    """List snippets"""
    snippets = vault.search(
        query="",
        language=args.language,
        tags=[args.tag] if args.tag else None,
        folder=args.folder,
    )
    
    snippets = snippets[:args.limit]
    
    if not snippets:
        ui.print_warning("No snippets found")
        return 0
    
    if args.json:
        import json
        data = [s.to_dict() for s in snippets]
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        for i, snippet in enumerate(snippets):
            ui.print_snippet_card(snippet.to_dict(), i)
    
    return 0


def cmd_search(args, vault: CodeVault, ui: TerminalUI):
    """Search snippets"""
    snippets = vault.search(
        query=args.query,
        language=args.language,
        tags=args.tag,
    )
    
    snippets = snippets[:args.limit]
    
    if not snippets:
        ui.print_warning(f"No results for '{args.query}'")
        return 0
    
    if args.json:
        import json
        data = [s.to_dict() for s in snippets]
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        ui.print_section(f"Results for '{args.query}' ({len(snippets)})")
        for i, snippet in enumerate(snippets):
            ui.print_snippet_card(snippet.to_dict(), i)
    
    return 0


def cmd_show(args, vault: CodeVault, ui: TerminalUI):
    """Show snippet details"""
    snippet = find_snippet(vault, args.id)
    
    if not snippet:
        ui.print_error(f"Snippet not found: {args.id}")
        return 1
    
    ui.print_snippet_card(snippet.to_dict(), show_code=args.code, max_code_lines=100)
    
    return 0


def cmd_copy(args, vault: CodeVault, ui: TerminalUI):
    """Copy snippet to clipboard"""
    snippet = find_snippet(vault, args.id)
    
    if not snippet:
        ui.print_error(f"Snippet not found: {args.id}")
        return 1
    
    if vault.copy_to_clipboard(snippet.id):
        ui.print_success(f"Copied '{snippet.title}' to clipboard")
        return 0
    else:
        ui.print_error("Failed to copy to clipboard. No clipboard tool available.")
        print("\nInstall one of: pbcopy (macOS), xclip/xsel (Linux), or clip (Windows)")
        return 1


def cmd_edit(args, vault: CodeVault, ui: TerminalUI):
    """Edit a snippet"""
    snippet = find_snippet(vault, args.id)
    
    if not snippet:
        ui.print_error(f"Snippet not found: {args.id}")
        return 1
    
    updates = {}
    
    if args.title:
        updates["title"] = args.title
    if args.language:
        updates["language"] = args.language
    if args.description is not None:
        updates["description"] = args.description
    if args.tags:
        updates["tags"] = [t.strip() for t in args.tags.split(",")]
    
    # Handle tag modifications
    if args.add_tags or args.remove_tags:
        current_tags = set(snippet.tags)
        
        if args.add_tags:
            current_tags.update(t.strip() for t in args.add_tags.split(","))
        
        if args.remove_tags:
            current_tags.difference_update(t.strip() for t in args.remove_tags.split(","))
        
        updates["tags"] = list(current_tags)
    
    if not updates:
        ui.print_warning("No changes specified")
        return 0
    
    updated = vault.update_snippet(snippet.id, **updates)
    
    if updated:
        ui.print_success(f"Updated snippet: {snippet.id}")
        return 0
    else:
        ui.print_error("Failed to update snippet")
        return 1


def cmd_delete(args, vault: CodeVault, ui: TerminalUI):
    """Delete a snippet"""
    snippet = find_snippet(vault, args.id)
    
    if not snippet:
        ui.print_error(f"Snippet not found: {args.id}")
        return 1
    
    if not args.force:
        if not ui.confirm(f"Delete '{snippet.title}'?", default=False):
            ui.print_info("Cancelled")
            return 0
    
    if vault.delete_snippet(snippet.id):
        ui.print_success(f"Deleted snippet: {snippet.id}")
        return 0
    else:
        ui.print_error("Failed to delete snippet")
        return 1


def cmd_fav(args, vault: CodeVault, ui: TerminalUI):
    """Toggle favorite status"""
    snippet = find_snippet(vault, args.id)
    
    if not snippet:
        ui.print_error(f"Snippet not found: {args.id}")
        return 1
    
    new_status = not snippet.favorite
    vault.update_snippet(snippet.id, favorite=new_status)
    
    status = "added to" if new_status else "removed from"
    ui.print_success(f"'{snippet.title}' {status} favorites")
    return 0


def cmd_tags(args, vault: CodeVault, ui: TerminalUI):
    """List all tags"""
    tags = vault.get_all_tags()
    
    if not tags:
        ui.print_warning("No tags found")
        return 0
    
    if args.sort == "count":
        tag_counts = [(tag, len(vault.get_snippets_by_tag(tag))) for tag in tags]
        tag_counts.sort(key=lambda x: x[1], reverse=True)
        
        for tag, count in tag_counts:
            print(f"  #{tag} ({count})")
    else:
        for tag in tags:
            count = len(vault.get_snippets_by_tag(tag))
            print(f"  #{tag} ({count})")
    
    return 0


def cmd_languages(args, vault: CodeVault, ui: TerminalUI):
    """List all languages"""
    languages = vault.get_all_languages()
    
    if not languages:
        ui.print_warning("No snippets found")
        return 0
    
    for lang in languages:
        count = len(vault.get_snippets_by_language(lang))
        print(f"  {lang} ({count})")
    
    return 0


def cmd_export(args, vault: CodeVault, ui: TerminalUI):
    """Export snippets"""
    output = args.output or f"codevault_export.{args.format}"
    
    if args.format in ("json",):
        if vault.export_json(output):
            ui.print_success(f"Exported to {output}")
            return 0
    elif args.format in ("markdown", "md"):
        if vault.export_markdown(output):
            ui.print_success(f"Exported to {output}")
            return 0
    
    ui.print_error("Export failed")
    return 1


def cmd_import(args, vault: CodeVault, ui: TerminalUI):
    """Import snippets"""
    merge = not args.replace
    count = vault.import_json(args.file, merge=merge)
    
    if count > 0:
        ui.print_success(f"Imported {count} snippets")
        return 0
    else:
        ui.print_error("Import failed")
        return 1


def cmd_stats(args, vault: CodeVault, ui: TerminalUI):
    """Show statistics"""
    stats = vault.get_stats()
    ui.print_stats(stats)
    return 0


def cmd_backup(args, vault: CodeVault, ui: TerminalUI):
    """Backup management"""
    storage = StorageEngine()
    
    if args.create:
        backup_path = storage.create_backup()
        if backup_path:
            ui.print_success(f"Backup created: {backup_path}")
            return 0
        else:
            ui.print_error("Backup failed")
            return 1
    
    elif args.list:
        backups = storage.list_backups()
        if not backups:
            ui.print_info("No backups found")
            return 0
        
        ui.print_section("Available Backups")
        for backup in backups:
            size_kb = backup["size"] / 1024
            print(f"  {backup['name']} ({size_kb:.1f} KB) - {backup['created'][:10]}")
        return 0
    
    elif args.restore:
        if storage.restore_backup(args.restore):
            ui.print_success(f"Restored from {args.restore}")
            return 0
        else:
            ui.print_error("Restore failed")
            return 1
    
    elif args.cleanup:
        removed = storage.cleanup_old_backups()
        ui.print_success(f"Removed {removed} old backups")
        return 0
    
    else:
        ui.print_info("Use --create, --list, --restore, or --cleanup")
        return 0


def cmd_config(args, vault: CodeVault, ui: TerminalUI):
    """Configuration"""
    storage = StorageEngine()
    
    if args.path:
        print(f"Config path: {storage.config_file}")
        print(f"Snippets path: {storage.snippets_file}")
        print(f"Backup path: {storage.backup_dir}")
        return 0
    
    elif args.set:
        key, value = args.set
        vault.config[key] = value
        storage.save_data(vault.config, "config.json")
        ui.print_success(f"Set {key} = {value}")
        return 0
    
    else:
        # Show current config
        import json
        print(json.dumps(vault.config, indent=2))
        return 0


def main():
    """Main entry point"""
    parser = create_parser()
    args = parser.parse_args()
    
    # Initialize
    vault = CodeVault()
    ui = TerminalUI()
    
    # Route commands
    if args.command is None:
        # No command - launch TUI
        run_tui()
        return 0
    
    commands = {
        "add": lambda: cmd_add(args, vault, ui),
        "list": lambda: cmd_list(args, vault, ui),
        "search": lambda: cmd_search(args, vault, ui),
        "show": lambda: cmd_show(args, vault, ui),
        "copy": lambda: cmd_copy(args, vault, ui),
        "edit": lambda: cmd_edit(args, vault, ui),
        "delete": lambda: cmd_delete(args, vault, ui),
        "fav": lambda: cmd_fav(args, vault, ui),
        "tags": lambda: cmd_tags(args, vault, ui),
        "languages": lambda: cmd_languages(args, vault, ui),
        "export": lambda: cmd_export(args, vault, ui),
        "import": lambda: cmd_import(args, vault, ui),
        "stats": lambda: cmd_stats(args, vault, ui),
        "backup": lambda: cmd_backup(args, vault, ui),
        "config": lambda: cmd_config(args, vault, ui),
    }
    
    if args.command in commands:
        return commands[args.command]()
    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    sys.exit(main())
