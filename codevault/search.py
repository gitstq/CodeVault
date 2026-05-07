"""
CodeVault Search Module - Fuzzy search engine for code snippets
"""

import re
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from difflib import SequenceMatcher


@dataclass
class SearchResult:
    """Search result with score and match info"""
    snippet_id: str
    title: str
    score: float
    matched_fields: List[str]
    highlights: Dict[str, str]


class FuzzySearchEngine:
    """
    Advanced fuzzy search engine for code snippets
    
    Features:
    - Fuzzy matching with configurable threshold
    - Multi-field search (title, code, tags, description)
    - Relevance scoring
    - Match highlighting
    - Search suggestions
    """
    
    def __init__(self, threshold: float = 0.6):
        """
        Initialize search engine
        
        Args:
            threshold: Minimum similarity score (0.0 to 1.0)
        """
        self.threshold = threshold
        self._search_history: List[str] = []
        self._max_history = 100
    
    def _calculate_similarity(self, s1: str, s2: str) -> float:
        """Calculate similarity between two strings"""
        return SequenceMatcher(None, s1.lower(), s2.lower()).ratio()
    
    def _fuzzy_match(self, query: str, text: str) -> Tuple[bool, float]:
        """
        Check if query fuzzy matches text
        
        Returns:
            Tuple of (matched, score)
        """
        query_lower = query.lower()
        text_lower = text.lower()
        
        # Exact match
        if query_lower == text_lower:
            return True, 1.0
        
        # Contains match
        if query_lower in text_lower:
            # Score based on relative length
            score = len(query) / len(text) if text else 0
            return True, max(0.8, score)
        
        # Word boundary match
        words = re.findall(r'\w+', text_lower)
        for word in words:
            if word.startswith(query_lower):
                return True, 0.7
        
        # Fuzzy match
        score = self._calculate_similarity(query_lower, text_lower)
        if score >= self.threshold:
            return True, score * 0.6
        
        # Check individual words
        for word in words:
            word_score = self._calculate_similarity(query_lower, word)
            if word_score >= self.threshold:
                return True, word_score * 0.5
        
        return False, 0.0
    
    def _highlight_match(self, text: str, query: str) -> str:
        """Highlight matched text"""
        if not query or not text:
            return text
        
        # Simple highlighting with case-insensitive match
        pattern = re.compile(re.escape(query), re.IGNORECASE)
        return pattern.sub(f"**{query}**", text)
    
    def search(
        self,
        query: str,
        snippets: List[dict],
        fields: Optional[List[str]] = None,
    ) -> List[SearchResult]:
        """
        Search snippets with fuzzy matching
        
        Args:
            query: Search query
            snippets: List of snippet dictionaries
            fields: Fields to search (default: all)
            
        Returns:
            List of SearchResult sorted by score
        """
        if not query.strip():
            return []
        
        if fields is None:
            fields = ["title", "description", "code", "tags", "language"]
        
        results = []
        
        for snippet in snippets:
            total_score = 0.0
            matched_fields = []
            highlights = {}
            
            # Search in each field
            for field in fields:
                value = snippet.get(field, "")
                
                if field == "tags":
                    # Special handling for tags (list)
                    tags = value if isinstance(value, list) else []
                    for tag in tags:
                        matched, score = self._fuzzy_match(query, tag)
                        if matched:
                            total_score += score * 1.5  # Boost tag matches
                            matched_fields.append(f"tag:{tag}")
                            highlights["tags"] = self._highlight_match(tag, query)
                            break
                elif field == "language":
                    # Exact match for language
                    if query.lower() == str(value).lower():
                        total_score += 1.0
                        matched_fields.append("language")
                        highlights["language"] = str(value)
                else:
                    # Regular field search
                    matched, score = self._fuzzy_match(query, str(value))
                    if matched:
                        # Weight by field importance
                        weight = {
                            "title": 2.0,
                            "description": 1.0,
                            "code": 0.8,
                        }.get(field, 1.0)
                        
                        total_score += score * weight
                        matched_fields.append(field)
                        
                        # Create highlight
                        if len(str(value)) < 200:
                            highlights[field] = self._highlight_match(str(value), query)
            
            if total_score > 0:
                results.append(SearchResult(
                    snippet_id=snippet.get("id", ""),
                    title=snippet.get("title", ""),
                    score=total_score,
                    matched_fields=matched_fields,
                    highlights=highlights,
                ))
        
        # Sort by score descending
        results.sort(key=lambda r: r.score, reverse=True)
        
        # Add to search history
        self._add_to_history(query)
        
        return results
    
    def _add_to_history(self, query: str):
        """Add query to search history"""
        if query in self._search_history:
            self._search_history.remove(query)
        self._search_history.insert(0, query)
        if len(self._search_history) > self._max_history:
            self._search_history.pop()
    
    def get_suggestions(
        self,
        partial: str,
        snippets: List[dict],
        max_suggestions: int = 5,
    ) -> List[str]:
        """
        Get search suggestions based on partial input
        
        Args:
            partial: Partial query string
            snippets: List of snippet dictionaries
            max_suggestions: Maximum number of suggestions
            
        Returns:
            List of suggestion strings
        """
        suggestions = set()
        partial_lower = partial.lower()
        
        # From search history
        for query in self._search_history:
            if query.lower().startswith(partial_lower):
                suggestions.add(query)
        
        # From snippet titles
        for snippet in snippets:
            title = snippet.get("title", "")
            if title.lower().startswith(partial_lower):
                suggestions.add(title)
            
            # From tags
            for tag in snippet.get("tags", []):
                if tag.lower().startswith(partial_lower):
                    suggestions.add(tag)
        
        # From languages
        for snippet in snippets:
            lang = snippet.get("language", "")
            if lang.lower().startswith(partial_lower):
                suggestions.add(lang)
        
        return sorted(suggestions)[:max_suggestions]
    
    def get_search_history(self, limit: int = 10) -> List[str]:
        """Get recent search history"""
        return self._search_history[:limit]
    
    def clear_history(self):
        """Clear search history"""
        self._search_history.clear()


class CodeSearchEngine(FuzzySearchEngine):
    """
    Specialized search engine for code content
    
    Additional features:
    - Code-specific tokenization
    - Identifier matching
    - Comment search
    """
    
    def _tokenize_code(self, code: str) -> List[str]:
        """Tokenize code into meaningful tokens"""
        # Extract identifiers, keywords, strings
        tokens = []
        
        # Identifiers and keywords
        tokens.extend(re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', code))
        
        # String literals
        tokens.extend(re.findall(r'["\']([^"\']*)["\']', code))
        
        # Comments
        tokens.extend(re.findall(r'//.*$|#.*$|/\*.*?\*/', code, re.MULTILINE | re.DOTALL))
        
        return [t.lower() for t in tokens if t]
    
    def search_code(
        self,
        query: str,
        snippets: List[dict],
    ) -> List[SearchResult]:
        """
        Search specifically in code content
        
        Args:
            query: Search query
            snippets: List of snippet dictionaries
            
        Returns:
            List of SearchResult
        """
        results = []
        query_tokens = self._tokenize_code(query)
        
        for snippet in snippets:
            code = snippet.get("code", "")
            code_tokens = self._tokenize_code(code)
            
            # Calculate token overlap
            if query_tokens:
                overlap = len(set(query_tokens) & set(code_tokens))
                total = len(set(query_tokens))
                score = overlap / total if total > 0 else 0
                
                if score >= self.threshold:
                    results.append(SearchResult(
                        snippet_id=snippet.get("id", ""),
                        title=snippet.get("title", ""),
                        score=score,
                        matched_fields=["code"],
                        highlights={"code": self._highlight_match(code, query)},
                    ))
        
        results.sort(key=lambda r: r.score, reverse=True)
        return results
