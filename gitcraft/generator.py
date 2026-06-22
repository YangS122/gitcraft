"""README generator with theme support for GitCraft."""

from typing import Dict

from gitcraft.stats import GitHubStats

# Theme definitions: each theme is a dict of style values
THEMES: Dict[str, dict] = {
    "default": {
        "badge_style": "flat-square",
        "stats_theme": "default",
        "trophy_theme": "flat",
        "header_color": "blue",
        "layout_width": "full",
    },
    "minimal": {
        "badge_style": "flat",
        "stats_theme": "graywhite",
        "trophy_theme": "onedark",
        "header_color": "gray",
        "layout_width": "compact",
    },
    "dark": {
        "badge_style": "for-the-badge",
        "stats_theme": "dark",
        "trophy_theme": "darkhub",
        "header_color": "darkblue",
        "layout_width": "full",
    },
    "gradient": {
        "badge_style": "for-the-badge",
        "stats_theme": "radical",
        "trophy_theme": "algolia",
        "header_color": "purple",
        "layout_width": "full",
    },
}

TEMPLATE = '''# Hi there, I'm @{username} 👋

{bio_section}
<p align="left">
  <a href="https://github.com/{username}">
    <img src="https://komarev.com/ghpvc/?username={username}&label=Profile%20Views&color={header_color}&style={badge_style}" alt="Profile views" />
  </a>
{badges}
</p>

---

## 🚀 About Me

{about_lines}

---

## 📊 GitHub Stats

{stats_section}

{languages_section}

{trophies_section}

---

## 🛠️ Tech Stack

{tech_stack}

---

<p align="center">
  <i>Generated with ❤️ by <a href="https://github.com/YangS122/gitcraft">GitCraft</a></i>
</p>
'''


class ProfileGenerator:
    """Generates themed GitHub profile README content."""

    def __init__(self, stats: GitHubStats, theme: str = "default"):
        self.stats = stats
        self.theme = THEMES.get(theme, THEMES["default"])

    def render(
        self,
        include_stats: bool = True,
        include_languages: bool = True,
        include_trophies: bool = True,
    ) -> str:
        """Render the full README as a string."""
        t = self.theme
        s = self.stats

        # Bio section
        bio_section = ""
        if s.bio:
            bio_section = f'> *"{s.bio}"*\n\n'

        # Badges
        badges = ""
        if s.blog:
            badges += f'\n  <a href="{s.blog}"><img src="https://img.shields.io/badge/Website-{t["header_color"]}?style={t["badge_style"]}&logo=google-chrome&logoColor=white" /></a>'
        if s.location:
            badges += f'\n  <img src="https://img.shields.io/badge/Location-{s.location.replace(" ", "%20")}-{t["header_color"]}?style={t["badge_style"]}" />'

        # About
        about_lines = []
        about_lines.append(f"- 🔭 I'm currently working on building awesome open-source tools")
        about_lines.append(f"- 🌱 I'm learning and growing every day as a developer")
        about_lines.append(f"- 👯 I'm looking to collaborate on interesting projects")
        about_lines.append(f"- 📫 Reach me on [GitHub](https://github.com/{s.username})")
        if s.public_repos > 0:
            about_lines.append(f"- 📦 I maintain {s.public_repos} public repositories")
        about_lines.append(f"- ⚡ Fun fact: My GitHub journey started on {s.created_at}")

        # Stats section
        stats_section = ""
        if include_stats:
            stats_section = f'''<p align="center">
  <img height="180em" src="https://github-readme-stats.vercel.app/api?username={s.username}&show_icons=true&theme={t["stats_theme"]}&hide_border=true&count_private=true" />
  <img height="180em" src="https://github-readme-streak-stats.herokuapp.com/?user={s.username}&theme={t["stats_theme"]}&hide_border=true" />
</p>'''

        # Languages
        languages_section = ""
        if include_languages:
            languages_section = f'''<p align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username={s.username}&layout=compact&theme={t["stats_theme"]}&hide_border=true" />
</p>'''

        # Trophies
        trophies_section = ""
        if include_trophies:
            trophies_section = f'''<p align="center">
  <img src="https://github-profile-trophy.vercel.app/?username={s.username}&theme={t["trophy_theme"]}&column=7&margin-w=15&margin-h=15&no-frame=true" />
</p>'''

        # Tech stack from languages
        tech_stack = ""
        if s.languages:
            top = s.top_languages(6)
            tech_stack = " ".join(
                f'<img src="https://img.shields.io/badge/-{lang}-{t["header_color"]}?style={t["badge_style"]}&logo={lang.lower()}&logoColor=white" />'
                for lang, _ in top
            )

        return TEMPLATE.format(
            username=s.username,
            bio_section=bio_section,
            header_color=t["header_color"],
            badge_style=t["badge_style"],
            badges=badges,
            about_lines="\n".join(about_lines),
            stats_section=stats_section,
            languages_section=languages_section,
            trophies_section=trophies_section,
            tech_stack=tech_stack or "*Exploring new technologies every day!*",
        )
