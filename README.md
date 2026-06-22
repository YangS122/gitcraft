# 🎨 GitCraft

> Craft beautiful, professional GitHub profile READMEs from your activity data — in seconds.

<p align="center">
  <img src="https://img.shields.io/pypi/v/gitcraft?style=flat-square&color=blue" alt="PyPI" />
  <img src="https://img.shields.io/pypi/pyversions/gitcraft?style=flat-square" alt="Python" />
  <img src="https://img.shields.io/github/license/YangS122/gitcraft?style=flat-square" alt="License" />
  <img src="https://img.shields.io/github/stars/YangS122/gitcraft?style=flat-square" alt="Stars" />
</p>

## ✨ Features

- 🔍 **Fetch GitHub Stats** — repos, stars, forks, followers, languages
- 🎨 **Multiple Themes** — default, minimal, dark, gradient
- 📊 **Rich README Output** — stats cards, streak charts, language breakdown, trophies
- 🛠️ **CLI-First** — clean command-line interface with [Click](https://click.palletsprojects.com/) and [Rich](https://rich.readthedocs.io/)
- ⚡ **Fast** — generates complete README in under 2 seconds

## 📦 Installation

`ash
pip install gitcraft
`

Or install from source:

`ash
git clone https://github.com/YangS122/gitcraft.git
cd gitcraft
pip install -e .
`

## 🚀 Quick Start

### Generate a Profile README

`ash
# Default theme
gitcraft generate YangS122

# Dark theme with custom output
gitcraft generate YangS122 --theme dark --output PROFILE.md

# Minimal style, no trophies
gitcraft generate YangS122 --theme minimal --no-trophies
`

### View Stats

`ash
gitcraft stats YangS122
`

### Preview Themes

`ash
gitcraft themes
`

## 🎨 Themes

| Theme | Style | Best For |
|-------|-------|----------|
| default | Clean blue, flat-square badges | General use |
| minimal | Gray, compact layout | Professional profiles |
| dark | Dark stats, bold badges | Dark-mode enthusiasts |
| gradient | Purple radical style | Creative developers |

## 📖 Example Output

Running gitcraft generate YangS122 --theme default creates a README with:

- 👋 Header with your username and bio
- 🔗 Social badges (website, location)
- 📊 GitHub stats cards with contribution graph
- 🔥 Streak statistics
- 📈 Top languages breakdown
- 🏆 GitHub profile trophies
- 🛠️ Tech stack badges

## 🧪 Development

`ash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v

# Check coverage
pytest tests/ --cov=gitcraft --cov-report=term-missing

# Lint
ruff check gitcraft/
`

## 🤝 Contributing

Contributions are welcome! Open an issue or submit a PR.

1. Fork the repository
2. Create your feature branch (git checkout -b feature/amazing-feature)
3. Commit your changes (git commit -m 'Add amazing feature')
4. Push to the branch (git push origin feature/amazing-feature)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

## 🙏 Acknowledgments

- [GitHub Readme Stats](https://github.com/anuraghazra/github-readme-stats) — stats cards
- [GitHub Profile Trophy](https://github.com/ryo-ma/github-profile-trophy) — trophy widget
- [Click](https://click.palletsprojects.com/) — CLI framework
- [Rich](https://rich.readthedocs.io/) — beautiful terminal output

---

<p align="center">
  <b>Made with ❤️ by <a href="https://github.com/YangS122">YangS122</a></b>
</p>
