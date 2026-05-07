"""
CodeVault Test Suite
"""

import pytest
import json
import tempfile
import os
from pathlib import Path

from codevault.core import CodeVault, Snippet
from codevault.search import FuzzySearchEngine
from codevault.storage import StorageEngine


class TestSnippet:
    """Tests for Snippet class"""
    
    def test_snippet_creation(self):
        """Test basic snippet creation"""
        snippet = Snippet(
            id="test123",
            title="Test Snippet",
            code="print('hello')",
            language="python",
        )
        
        assert snippet.id == "test123"
        assert snippet.title == "Test Snippet"
        assert snippet.code == "print('hello')"
        assert snippet.language == "python"
        assert snippet.tags == []
        assert snippet.favorite is False
        assert snippet.usage_count == 0
    
    def test_snippet_auto_id(self):
        """Test automatic ID generation"""
        snippet = Snippet(
            id="",
            title="Auto ID Test",
            code="x = 1",
            language="python",
        )
        
        assert len(snippet.id) == 12
        assert snippet.id.isalnum()
    
    def test_snippet_tags_normalization(self):
        """Test tag normalization"""
        snippet = Snippet(
            id="test",
            title="Tags Test",
            code="pass",
            language="python",
            tags=["  Python  ", "CLI", "", "  test  "],
        )
        
        assert snippet.tags == ["python", "cli", "test"]
    
    def test_snippet_matches_query(self):
        """Test query matching"""
        snippet = Snippet(
            id="test",
            title="Async Function",
            code="async def hello(): pass",
            language="python",
            description="An async function example",
            tags=["async", "python"],
        )
        
        assert snippet.matches_query("async")
        assert snippet.matches_query("python")
        assert snippet.matches_query("function")
        assert snippet.matches_query("ASYNC")  # Case insensitive
        assert not snippet.matches_query("javascript")
    
    def test_snippet_to_dict(self):
        """Test serialization"""
        snippet = Snippet(
            id="test",
            title="Dict Test",
            code="pass",
            language="python",
        )
        
        data = snippet.to_dict()
        
        assert data["id"] == "test"
        assert data["title"] == "Dict Test"
        assert data["language"] == "python"
        assert "created_at" in data


class TestCodeVault:
    """Tests for CodeVault class"""
    
    @pytest.fixture
    def temp_vault(self):
        """Create a temporary vault for testing"""
        with tempfile.TemporaryDirectory() as tmpdir:
            vault = CodeVault(storage_path=tmpdir)
            yield vault
    
    def test_add_snippet(self, temp_vault):
        """Test adding a snippet"""
        snippet = temp_vault.add_snippet(
            title="Test",
            code="print('test')",
            language="python",
            tags=["test"],
        )
        
        assert snippet.id in temp_vault
        assert snippet.title == "Test"
        assert temp_vault.count == 1
    
    def test_get_snippet(self, temp_vault):
        """Test retrieving a snippet"""
        added = temp_vault.add_snippet(
            title="Get Test",
            code="pass",
            language="python",
        )
        
        retrieved = temp_vault.get_snippet(added.id)
        
        assert retrieved is not None
        assert retrieved.title == "Get Test"
    
    def test_update_snippet(self, temp_vault):
        """Test updating a snippet"""
        snippet = temp_vault.add_snippet(
            title="Original",
            code="pass",
            language="python",
        )
        
        updated = temp_vault.update_snippet(
            snippet.id,
            title="Updated",
            tags=["new-tag"],
        )
        
        assert updated is not None
        assert updated.title == "Updated"
        assert "new-tag" in updated.tags
    
    def test_delete_snippet(self, temp_vault):
        """Test deleting a snippet"""
        snippet = temp_vault.add_snippet(
            title="To Delete",
            code="pass",
            language="python",
        )
        
        assert temp_vault.delete_snippet(snippet.id) is True
        assert snippet.id not in temp_vault
        assert temp_vault.count == 0
    
    def test_search_by_query(self, temp_vault):
        """Test search functionality"""
        temp_vault.add_snippet(
            title="Async Helper",
            code="async def helper(): pass",
            language="python",
            tags=["async"],
        )
        temp_vault.add_snippet(
            title="Sync Helper",
            code="def helper(): pass",
            language="python",
        )
        
        results = temp_vault.search("async")
        
        assert len(results) == 1
        assert results[0].title == "Async Helper"
    
    def test_search_by_language(self, temp_vault):
        """Test filtering by language"""
        temp_vault.add_snippet(
            title="Python Code",
            code="pass",
            language="python",
        )
        temp_vault.add_snippet(
            title="JavaScript Code",
            code="console.log('hi')",
            language="javascript",
        )
        
        results = temp_vault.search(language="python")
        
        assert len(results) == 1
        assert results[0].language == "python"
    
    def test_search_by_tags(self, temp_vault):
        """Test filtering by tags"""
        temp_vault.add_snippet(
            title="Tagged",
            code="pass",
            language="python",
            tags=["important", "tested"],
        )
        temp_vault.add_snippet(
            title="Untagged",
            code="pass",
            language="python",
        )
        
        results = temp_vault.search(tags=["important"])
        
        assert len(results) == 1
        assert "important" in results[0].tags
    
    def test_get_stats(self, temp_vault):
        """Test statistics"""
        temp_vault.add_snippet(
            title="Python 1",
            code="pass",
            language="python",
            tags=["test"],
        )
        temp_vault.add_snippet(
            title="JavaScript 1",
            code="pass",
            language="javascript",
            tags=["test"],
        )
        
        stats = temp_vault.get_stats()
        
        assert stats["total_snippets"] == 2
        assert stats["total_tags"] == 1
        assert "python" in stats["languages"]
        assert "javascript" in stats["languages"]
    
    def test_export_import_json(self, temp_vault):
        """Test JSON export and import"""
        temp_vault.add_snippet(
            title="Export Test",
            code="pass",
            language="python",
        )
        
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            export_path = f.name
        
        try:
            # Export
            assert temp_vault.export_json(export_path) is True
            
            # Clear and import
            temp_vault.clear_all()
            assert temp_vault.count == 0
            
            count = temp_vault.import_json(export_path)
            assert count == 1
            assert temp_vault.count == 1
        finally:
            os.unlink(export_path)


class TestFuzzySearchEngine:
    """Tests for search engine"""
    
    def test_fuzzy_match(self):
        """Test fuzzy matching"""
        engine = FuzzySearchEngine(threshold=0.6)
        
        matched, score = engine._fuzzy_match("pythn", "python")
        assert matched is True
        
        matched, score = engine._fuzzy_match("xyz", "python")
        assert matched is False
    
    def test_search_snippets(self):
        """Test searching snippets"""
        engine = FuzzySearchEngine()
        
        snippets = [
            {
                "id": "1",
                "title": "Python Async",
                "code": "async def hello(): pass",
                "language": "python",
                "tags": ["async"],
            },
            {
                "id": "2",
                "title": "JavaScript Promise",
                "code": "Promise.resolve()",
                "language": "javascript",
                "tags": ["promise"],
            },
        ]
        
        results = engine.search("python", snippets)
        
        assert len(results) >= 1
        assert results[0].snippet_id == "1"
    
    def test_get_suggestions(self):
        """Test search suggestions"""
        engine = FuzzySearchEngine()
        
        snippets = [
            {"title": "Python Helper", "tags": ["python", "helper"]},
            {"title": "JavaScript Utils", "tags": ["javascript"]},
        ]
        
        suggestions = engine.get_suggestions("py", snippets)
        
        assert "Python Helper" in suggestions


class TestStorageEngine:
    """Tests for storage engine"""
    
    def test_save_and_load(self):
        """Test saving and loading data"""
        with tempfile.TemporaryDirectory() as tmpdir:
            storage = StorageEngine(tmpdir)
            
            data = {"test": "data", "count": 42}
            assert storage.save_data(data, "test.json") is True
            
            loaded = storage.load_data("test.json")
            assert loaded == data
    
    def test_backup(self):
        """Test backup creation"""
        with tempfile.TemporaryDirectory() as tmpdir:
            storage = StorageEngine(tmpdir)
            
            # Create initial data
            storage.save_data({"snippets": []}, "snippets.json")
            
            # Create backup
            backup_path = storage.create_backup()
            assert backup_path is not None
            
            # List backups
            backups = storage.list_backups()
            assert len(backups) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
