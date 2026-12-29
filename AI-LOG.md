# AI Usage Log — SetReady (`sosc-challenge-2`)

## What I Used

- **DeepSeek V4.1 Flash 1214** (full session in `ai-session.md`) — Used it to set up the basic Flask app, wire up the Gemini API, sort out the `.env` bug, add the UI polish, and run local tests.
-Link:- deepseek-ai/DeepSeek-V4.1-Flash-1214 on Hugging Face
- **Google Gemini (Chat)** — Used it to clean up `README.md`, structure the setup steps, and catch an exposed API key sitting in `ai-session.md`.
- **Google Gemini API (`gemini-3.5-flash-lite`)** — What SetReady calls under the hood to turn pasted project files into setup commands.

## How It Went

## How I Built It
* First, I searched what problems beginners face while working with open source and selected the problem statement to build my tool.
* At the start, I first made a basic working version (just a template/UI) that did not use any API at all—it only showed back the selected OS and pasted text so I could test the form. This included a single `/` route in `app.py`, inline CSS in `templates/index.html`, `requirements.txt`, and `.env.example`, while making sure `.env` was already listed in `.gitignore`.
* Only after making sure the basic app was created and working properly did I start connecting it to the API key. Initially, it had just a single text box for entering `README.md`, `requirements.txt`, and `package.json`, so I changed it into three different optional text boxes to keep everything clearer and easier to paste. Along the way, I hooked up `google-genai` with `python-dotenv`, added simple error handling, and included a **Copy Commands** button.
* I also ran into a bug where the app kept saying no API key was found even though it was in `.env`, which was fixed by loading `.env` directly from the same folder as `app.py` (`Path(__file__).resolve().parent / ".env"`) on each request and removing the placeholder check. When `gemini-2.5-flash` returned a `404` error for new users, I switched the model to `gemini-3.5-flash-lite` and updated the badge at the top of the page to match.
* To make the app feel smoother to use, I updated the loading state: when I first clicked **Generate**, it only showed a loading spinner, which could make users feel like there was a network issue or that the page was stuck, so I changed it to display **"Generating your setup guide..."** clearly next to the spinner. I also added a **Download Script** button using plain JavaScript (with no extra AI call) that turns the displayed commands into a runnable `setup.bat` file for Windows or `setup.sh` for macOS and Linux.
* On my own, I decided the user flow and kept the tool simple for beginners, tested it with real `README.md`, `requirements.txt`, and `package.json` inputs at `http://127.0.0.1:5000`, caught UI issues (like the unclear loading spinner) and the `.env` / model errors, verified that the generated commands, **Copy Commands**, and **Download Script** worked for each OS, kept my API key out of Git and the chat log, and wrote clear setup steps in `README.md` so anyone can run it easily.

## Bonus — API Key Handling

- Integrated the Google Gemini API (`gemini-3.5-flash-lite`) using `python-dotenv`.
- The real `API_KEY` is loaded from `.env` (kept out of Git via `.gitignore`), with `.env.example` included as a safe template.
- Added error handling if the API key is missing or invalid.
