# Discord Quest Launcher

A lightweight Python/Tkinter utility that generates and launches dummy executable structures to help trigger process detection for Discord Quests.

## Features
- **Auto-Matching Paths:** Pre-configured directory structures for popular games (Marvel Tōkon, Helldivers 2, Modern Warfare series, etc.).
- **Auto Steam Manifests:** Generates `.acf` manifest files for tricky Steam Quests like *MARVEL Tōkon: Fighting Souls*.
- **Live Search Suggestions:** Real-time filtering as you type game names in the search bar.
- **Dark Mode Support:** Built-in dark mode toggle for comfortable viewing.
- **Standalone Binary:** Compiles into a single `.exe` using C# `csc.exe` with zero external dependencies required at runtime.

## How to Use (Pre-Built Executable)
1. Go to the **[Releases](../../releases)** section on the right.
2. Download `DiscordQuestLauncher.exe`.
3. Run the application, pick your game preset (or search for it), and click **Launch Game Dummy**.
4. Restart or reload Discord (`Ctrl + R`) to trigger the quest detection banner.

## Running from Source
Ensure you have Python 3.10+ installed.

```bash
# Clone the repository
git clone [https://github.com/YOUR_USERNAME/Discord-Quest-Launcher.git](https://github.com/YOUR_USERNAME/Discord-Quest-Launcher.git)
cd Discord-Quest-Launcher

# Run the app
python discord_quest_app.py
```
### Support the Project
If you like this tool and want to support my work, you can donate via PayPal:
[![PayPal](https://img.shields.io/badge/Donate-PayPal-blue.svg)](https://paypal.me/abdoml22?locale.x=en_US&country.x=MA)
