# Blogger Comment Automation Bot

An automation tool built with Python and Playwright that automatically posts random comments to Blogger posts using the `#comment-editor` iframe structure.

## Features
- **Iframe Support:** Automatically detects and interacts with Blogger's dynamic `#comment-editor` iframe.
- **Lossless Typing:** Prevents partial text submission caused by focus loss and validates character count before publishing.
- **Random Pool & Delays:** Selects comments randomly from a customizable pool and applies natural wait times between actions.
- **Error Handling:** If a timeout or error occurs on a specific page, the bot logs the error and continues to the next URL without crashing.

## Prerequisites (Blogger Settings)
To allow the bot to post comments without signing in, configure the following setting in your Blogger dashboard:
- **Settings > Comments > Who can comment:** `Anyone (includes Anonymous)`

## Installation

1. Clone the repository to your local machine:
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
   cd YOUR_REPO
   ```

2. Install the required Python library:
   ```bash
   pip install -r requirements.txt
   ```

3. Install the Playwright Chromium driver:
   ```bash
   python -m playwright install chromium
   ```

## Usage

1. Open `bot.py` and add your target Blogger post links to the `URLS` list.
2. Optionally, customize the `YORUMLAR` list with your own comments.
3. Run the bot:
   ```bash
   python bot.py
   ```

> **Note:** The bot runs in visible mode (`headless=False`) by default. If Google reCAPTCHA appears due to frequent requests, you can manually complete the verification directly in the browser window.

## Disclaimer
This tool is intended for educational, testing, and personal blog automation purposes only. Using it for spamming third-party websites is not recommended; the user assumes full responsibility for its use.
