"""Tests for gitcraft.stats module."""

import json
from unittest.mock import MagicMock, patch

import pytest

from gitcraft.stats import GitHubStats


class TestGitHubStats:
    def test_init(self):
        stats = GitHubStats("testuser")
        assert stats.username == "testuser"
        assert stats.public_repos == 0

    def test_top_languages_empty(self):
        stats = GitHubStats("testuser")
        assert stats.top_languages() == []

    def test_top_languages_with_data(self):
        stats = GitHubStats("testuser")
        stats.languages = [("Python", 5), ("JavaScript", 3), ("Go", 2)]
        result = stats.top_languages(2)
        assert len(result) == 2
        assert result[0] == ("Python", 50.0)
        assert result[1] == ("JavaScript", 30.0)

    def test_fetch(self):
        mock_session = MagicMock()

        mock_user_resp = MagicMock()
        mock_user_resp.status_code = 200
        mock_user_resp.json.return_value = {
            "public_repos": 5,
            "followers": 10,
            "following": 3,
            "avatar_url": "https://example.com/avatar.png",
            "bio": "Test bio",
            "blog": "https://example.com",
            "company": "TestCorp",
            "location": "Earth",
            "created_at": "2024-01-01T00:00:00Z",
        }

        mock_repo_resp = MagicMock()
        mock_repo_resp.status_code = 200
        mock_repo_resp.json.return_value = [
            {"stargazers_count": 5, "forks_count": 2, "language": "Python"},
            {"stargazers_count": 3, "forks_count": 1, "language": "JavaScript"},
            {"stargazers_count": 0, "forks_count": 0, "language": None},
        ]

        mock_session.get.side_effect = [mock_user_resp, mock_repo_resp]

        stats = GitHubStats("testuser", _session=mock_session)
        stats.fetch()

        assert stats.public_repos == 5
        assert stats.followers == 10
        assert stats.total_stars == 8
        assert stats.total_forks == 3
        assert len(stats.languages) == 2
        assert stats.languages[0] == ("Python", 1)


class TestProfileGenerator:
    def test_theme_selection(self):
        from gitcraft.generator import ProfileGenerator, THEMES

        stats = GitHubStats("testuser")
        gen = ProfileGenerator(stats, theme="dark")
        assert gen.theme == THEMES["dark"]

    def test_default_theme_fallback(self):
        from gitcraft.generator import ProfileGenerator, THEMES

        stats = GitHubStats("testuser")
        gen = ProfileGenerator(stats, theme="nonexistent")
        assert gen.theme == THEMES["default"]

    def test_render_basic(self):
        from gitcraft.generator import ProfileGenerator

        stats = GitHubStats("testuser")
        stats.bio = "Hello World"
        stats.location = "Mars"
        stats.created_at = "2024-01-01"
        stats.languages = [("Python", 3)]

        gen = ProfileGenerator(stats, theme="minimal")
        result = gen.render()

        assert "@testuser" in result
        assert "Hello World" in result
        assert "Mars" in result
        assert "GitCraft" in result

    def test_render_no_extras(self):
        from gitcraft.generator import ProfileGenerator

        stats = GitHubStats("testuser")
        stats.created_at = "2024-01-01"

        gen = ProfileGenerator(stats)
        result = gen.render(
            include_stats=False,
            include_languages=False,
            include_trophies=False,
        )

        assert "github-readme-stats" not in result
        assert "github-profile-trophy" not in result