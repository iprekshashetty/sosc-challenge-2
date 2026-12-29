# SetReady

## The Problem

When beginners clone a project from GitHub, it's often hard to know what to install first and which commands work on their OS. SetReady makes that easier by turning those files into simple, step-by-step setup instructions.

## What It Does

SetReady is a beginner-friendly web app that turns messy project files (README.md, package.json, and requirements.txt) into clear, step-by-step setup instructions for your computer—plus a one-click script you can download and run.

Reads your files for you: Uses Google Gemini AI to look at your project files and find what needs to be installed and how to run the app.

Gives the right commands: Shows the exact commands that work on your system (Windows, Mac, or Linux).

One-click download: Gives you a ready-to-run file (setup.bat for Windows or setup.sh for Mac/Linux) so you don't have to copy and paste every command yourself.

## Features

- **AI Setup Guide (Gemini 3.5 Flash-Lite):** Paste your `README.md`, `package.json`, and `requirements.txt`, choose your OS, and generate tailored setup steps.
- **Loading Status:** Shows a clear "Generating your setup guide..." indicator while waiting for the API response.
- **Download Script (Non-AI):** Converts the displayed setup commands directly into a runnable `setup.bat` (Windows) or `setup.sh` (macOS/Linux) file without making another AI call.

## Tech Stack

- Python & Flask
- Google Gemini API (`gemini-3.5-flash-lite`)
- `python-dotenv`
- HTML / CSS / JavaScript

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/iprekshashetty/sosc-challenge-2.git
cd sosc-challenge-2
```

### 2. Create a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment

```bash
# Windows (Command Prompt)
copy .env.example .env
# macOS/Linux
cp .env.example .env
# Edit .env and add your GEMINI API KEY
```

### 5. Run the app

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser, paste your project files, select your OS, and click **Generate**. _(Optional: click **Download Script** to save the commands as `setup.bat` or `setup.sh`.)_
