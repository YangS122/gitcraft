"""GitHub statistics fetcher for GitCraft."""

from dataclasses import dataclass, field
from typing import List, Tuple

import requests


@dataclass
class GitHubStats:
    """Container for fetched GitHub user statistics."""

    username: str
    public_repos: int = 0
    followers: int = 0
    following: int = 0
    total_stars: int = 0
    total_forks: int = 0
    languages: List[Tuple[str, int]] = field(default_factory=list)
    avatar_url: str = ""
    bio: str = ""
    blog: str = ""
    company: str = ""
    location: str = ""
    created_at: str = ""

    _session: requests.Session = field(default_factory=requests.Session, repr=False)

    def fetch(self):
        """Fetch stats from the GitHub API."""
        headers = {"Accept": "application/vnd.github.v3+json", "User-Agent": "gitcraft"}
        base = "https://api.github.com"

        # Fetch user profile
        resp = self._session.get(f"{base}/users/{self.username}", headers=headers, timeout=30)
        resp.raise_for_status()
        user = resp.json()

        self.public_repos = user.get("public_repos", 0)
        self.followers = user.get("followers", 0)
        self.following = user.get("following", 0)
        self.avatar_url = user.get("avatar_url", "")
        self.bio = user.get("bio") or ""
        self.blog = user.get("blog") or ""
        self.company = user.get("company") or ""
        self.location = user.get("location") or ""
        self.created_at = user.get("created_at", "")[:10]

        # Fetch repos
        repos_resp = self._session.get(
            f"{base}/users/{self.username}/repos?per_page=100&sort=updated",
            headers=headers,
            timeout=30,
        )
        repos_resp.raise_for_status()
        repos = repos_resp.json()

        self.total_stars = sum(r.get("stargazers_count", 0) for r in repos)
        self.total_forks = sum(r.get("forks_count", 0) for r in repos)

        # Aggregate languages
        lang_counts = {}
        for repo in repos:
            lang = repo.get("language")
            if lang:
                lang_counts[lang] = lang_counts.get(lang, 0) + 1

        self.languages = sorted(lang_counts.items(), key=lambda x: x[1], reverse=True)

    def top_languages(self, n: int = 5) -> List[Tuple[str, float]]:
        """Return top N languages with percentages."""
        if not self.languages:
            return []
        total = sum(c for _, c in self.languages)
        return [(lang, count / total * 100) for lang, count in self.languages[:n]]
