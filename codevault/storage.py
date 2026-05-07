"""
CodeVault Storage Module - Data persistence and backup engine
"""

import json
import shutil
import gzip
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, List, Dict, Any
import os


class StorageEngine:
    """
    Storage engine for CodeVault data persistence
    
    Features:
    - JSON-based storage
    - Automatic backups
    - Data migration
    - Compression support
    - Import/Export utilities
    """
    
    def __init__(self, storage_path: Optional[str] = None):
        """
        Initialize storage engine
        
        Args:
            storage_path: Base path for storage. Defaults to ~/.codevault/
        """
        if storage_path:
            self.base_path = Path(storage_path)
        else:
            self.base_path = Path.home() / ".codevault"
        
        self.base_path.mkdir(parents=True, exist_ok=True)
        
        # Storage files
        self.snippets_file = self.base_path / "snippets.json"
        self.config_file = self.base_path / "config.json"
        self.backup_dir = self.base_path / "backups"
        self.cache_dir = self.base_path / "cache"
        
        # Create directories
        self.backup_dir.mkdir(exist_ok=True)
        self.cache_dir.mkdir(exist_ok=True)
    
    def save_data(
        self,
        data: Dict[str, Any],
        filename: Optional[str] = None,
        compress: bool = False,
    ) -> bool:
        """
        Save data to storage
        
        Args:
            data: Data dictionary to save
            filename: Optional custom filename
            compress: Whether to compress the file
            
        Returns:
            True if successful
        """
        try:
            filepath = self.base_path / (filename or "data.json")
            
            if compress:
                filepath = filepath.with_suffix(".json.gz")
                with gzip.open(filepath, "wt", encoding="utf-8") as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
            else:
                with open(filepath, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception:
            return False
    
    def load_data(
        self,
        filename: Optional[str] = None,
        compressed: bool = False,
    ) -> Optional[Dict[str, Any]]:
        """
        Load data from storage
        
        Args:
            filename: Optional custom filename
            compressed: Whether the file is compressed
            
        Returns:
            Data dictionary or None if failed
        """
        try:
            filepath = self.base_path / (filename or "data.json")
            
            if compressed:
                filepath = filepath.with_suffix(".json.gz")
                if not filepath.exists():
                    filepath = filepath.with_suffix(".json")
                    compressed = False
            
            if not filepath.exists():
                return None
            
            if compressed or filepath.suffix == ".gz":
                with gzip.open(filepath, "rt", encoding="utf-8") as f:
                    return json.load(f)
            else:
                with open(filepath, "r", encoding="utf-8") as f:
                    return json.load(f)
        except Exception:
            return None
    
    def create_backup(self, prefix: str = "backup") -> Optional[str]:
        """
        Create a backup of current data
        
        Args:
            prefix: Backup filename prefix
            
        Returns:
            Backup filepath or None if failed
        """
        try:
            if not self.snippets_file.exists():
                return None
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"{prefix}_{timestamp}.json.gz"
            backup_path = self.backup_dir / backup_name
            
            # Read current data
            with open(self.snippets_file, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            # Write compressed backup
            with gzip.open(backup_path, "wt", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            return str(backup_path)
        except Exception:
            return None
    
    def restore_backup(self, backup_path: str) -> bool:
        """
        Restore data from a backup
        
        Args:
            backup_path: Path to backup file
            
        Returns:
            True if successful
        """
        try:
            backup_file = Path(backup_path)
            if not backup_file.exists():
                return False
            
            # Read backup
            if backup_file.suffix == ".gz":
                with gzip.open(backup_file, "rt", encoding="utf-8") as f:
                    data = json.load(f)
            else:
                with open(backup_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
            
            # Write to snippets file
            with open(self.snippets_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception:
            return False
    
    def list_backups(self) -> List[Dict[str, Any]]:
        """
        List all available backups
        
        Returns:
            List of backup info dictionaries
        """
        backups = []
        
        for backup_file in sorted(
            self.backup_dir.glob("*.json.gz"),
            key=lambda p: p.stat().st_mtime,
            reverse=True
        ):
            stat = backup_file.stat()
            backups.append({
                "path": str(backup_file),
                "name": backup_file.name,
                "size": stat.st_size,
                "created": datetime.fromtimestamp(stat.st_mtime).isoformat(),
            })
        
        return backups
    
    def cleanup_old_backups(
        self,
        max_age_days: int = 30,
        max_count: int = 20,
    ) -> int:
        """
        Clean up old backups
        
        Args:
            max_age_days: Maximum age in days
            max_count: Maximum number of backups to keep
            
        Returns:
            Number of backups removed
        """
        removed = 0
        cutoff = datetime.now() - timedelta(days=max_age_days)
        
        backups = sorted(
            self.backup_dir.glob("*.json.gz"),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        
        for i, backup in enumerate(backups):
            # Remove if too many
            if i >= max_count:
                backup.unlink()
                removed += 1
                continue
            
            # Remove if too old
            mtime = datetime.fromtimestamp(backup.stat().st_mtime)
            if mtime < cutoff:
                backup.unlink()
                removed += 1
        
        return removed
    
    def export_to_file(
        self,
        data: Dict[str, Any],
        filepath: str,
        format: str = "json",
    ) -> bool:
        """
        Export data to external file
        
        Args:
            data: Data to export
            filepath: Output file path
            format: Export format (json, json.gz)
            
        Returns:
            True if successful
        """
        try:
            output_path = Path(filepath)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            if format == "json.gz" or output_path.suffix == ".gz":
                with gzip.open(output_path, "wt", encoding="utf-8") as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
            else:
                with open(output_path, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception:
            return False
    
    def import_from_file(
        self,
        filepath: str,
    ) -> Optional[Dict[str, Any]]:
        """
        Import data from external file
        
        Args:
            filepath: Input file path
            
        Returns:
            Imported data or None if failed
        """
        try:
            input_path = Path(filepath)
            if not input_path.exists():
                return None
            
            if input_path.suffix == ".gz":
                with gzip.open(input_path, "rt", encoding="utf-8") as f:
                    return json.load(f)
            else:
                with open(input_path, "r", encoding="utf-8") as f:
                    return json.load(f)
        except Exception:
            return None
    
    def get_storage_info(self) -> Dict[str, Any]:
        """
        Get storage information
        
        Returns:
            Storage info dictionary
        """
        info = {
            "base_path": str(self.base_path),
            "snippets_file_exists": self.snippets_file.exists(),
            "snippets_file_size": 0,
            "config_file_exists": self.config_file.exists(),
            "backup_count": 0,
            "backup_total_size": 0,
            "cache_size": 0,
        }
        
        if self.snippets_file.exists():
            info["snippets_file_size"] = self.snippets_file.stat().st_size
        
        backups = list(self.backup_dir.glob("*.json.gz"))
        info["backup_count"] = len(backups)
        info["backup_total_size"] = sum(b.stat().st_size for b in backups)
        
        # Calculate cache size
        cache_size = sum(
            f.stat().st_size
            for f in self.cache_dir.rglob("*")
            if f.is_file()
        )
        info["cache_size"] = cache_size
        
        return info
    
    def clear_cache(self) -> bool:
        """Clear all cached data"""
        try:
            shutil.rmtree(self.cache_dir)
            self.cache_dir.mkdir(exist_ok=True)
            return True
        except Exception:
            return False
    
    def migrate_data(
        self,
        old_version: str,
        new_version: str,
        data: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Migrate data between versions
        
        Args:
            old_version: Current data version
            new_version: Target version
            data: Data to migrate
            
        Returns:
            Migrated data
        """
        # Currently only version 1.0.0 exists
        # Add migration logic here when versions change
        data["version"] = new_version
        return data
