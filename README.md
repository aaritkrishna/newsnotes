# NewsNotes
A macOS desktop widget that shows the day's top stories from NPR as sticky notes.

![screenshot](docs/how_they_look.png)

## Requirements
- macOS
- Apple Command Line Tools, which provide `/usr/bin/python3`. The widget calls this Python directly.

## Setup
1. Install the Command Line Tools if you don't already have them:
   ```bash
   xcode-select --install
   ```
   If it says they're already installed, you're set.
2. Check that Python works:
   ```bash
   /usr/bin/python3 --version
   ```
   You should see something like `Python 3.9.6`. 

3. Clone the repo into `~/Documents/newsnotes`:
   ```bash
   git clone https://github.com/aaritkrishna/newsnotes ~/Documents/newsnotes
   cd ~/Documents/newsnotes
   ```
4. Install the requirements using the following command:
   ```bash
   /usr/bin/python3 -m pip install --user -r requirements.txt
   ```
5. Install Übersicht from https://tracesof.net/uebersicht/
6. Link the widget (run this from inside the repo):
   ```bash
   ln -s "$PWD/newsnotes.widget" "$HOME/Library/Application Support/Übersicht/widgets/newsnotes.widget"
   ```
7. In Übersicht Preferences, make sure **Send to Background** is unchecked for this widget. If it's checked, clicking the sticky notes does nothing.

## How it works
- First time running, each day, the widget runs the check for the date in stories.json. If it is out of date, the RSS file for NPR is fetched, then the values from the RSS file are turned into stories.json alongside today's date. 
- On later runs, if the date matches, nothing is changed.
- With no Wi-Fi, the program falls back on the saved cache.
- Clicking the sticky note opens the news story in your preferred browser.
- Dupes (Articles with the same title as one from the day before) are removed.

## Known limitations
- Hacker News feed has no real descriptions
- repo must be cloned to ~/Documents/newsnotes


## Future plans
- Add Hacker News feed
- Higher quality descriptions by sending the article to a locally hosted LLM 
- Dismiss, pin, remind me later options on notes


## Tech stack
- **Languages:** Python 3, JSX
- **Libraries / tools:** `feedparser`, Übersicht (macOS)
- **Data storage:** `stories.json` (date + cached stories)

