"""SetReady: a small Flask app that generates OS-specific setup commands.

The user pastes any of README.md, requirements.txt, or package.json, picks an
operating system, and Gemini turns those files into numbered terminal steps.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template, request
from google import genai

# Always look for the .env file in the same folder as app.py. Using __file__
# means this still works if the app is started from a different directory.
# Real secrets stay out of Git because .env is listed in .gitignore.
ENV_PATH = Path(__file__).resolve().parent / ".env"

# All page styles and scripts live in the template, so no static folder is needed.
app = Flask(__name__, static_folder=None)

# Options shown in the operating system dropdown.
OS_CHOICES = ("Windows", "macOS", "Linux")

# Form field name -> label used in the prompt shown to Gemini.
FILE_FIELDS = (
    ("readme_text", "README.md"),
    ("requirements_text", "requirements.txt"),
    ("package_text", "package.json"),
)

# The model requested for this project.
MODEL_NAME = "gemini-3.5-flash-lite"


def get_api_key():
    """Load the .env file next to app.py and return API_KEY, or an empty string."""
    # Load on each request so a newly added or edited .env is picked up without
    # restarting the server. override=True lets the project's .env win over an
    # empty or stale API_KEY that may already exist in the shell environment.
    # utf-8-sig also reads .env files saved with a Windows byte-order mark.
    load_dotenv(dotenv_path=ENV_PATH, override=True, encoding="utf-8-sig")
    return os.getenv("API_KEY", "").strip()


def build_prompt(selected_os, combined_files):
    """Build the instructions that are sent to Gemini."""
    return f"""You are SetReady, an assistant that turns project files into terminal setup steps.

Target operating system: {selected_os}

Project files provided by the user:
{combined_files}

Write clean, numbered setup steps for {selected_os}. Follow these rules:
- Put the steps in the order the user should run them.
- For each step, write a short one-line explanation, then the exact terminal command on the next line.
- Use shell syntax and commands that work on {selected_os}.
- Base the steps on the files above. If an important detail is missing, use a standard approach and say so briefly in the explanation.
- Return plain text only: no markdown code fences, no introduction, and no closing summary.
- Use exactly this layout for every step:
1. Short explanation of the first step
   command to run
2. Short explanation of the second step
   command to run
"""


@app.route("/", methods=["GET", "POST"])
def index():
    """Show the form on GET and generate setup steps on POST."""
    selected_os = OS_CHOICES[0]
    # Keep each textarea's value so the user does not lose their paste on POST.
    file_values = {field: "" for field, _ in FILE_FIELDS}
    generated_commands = ""
    error_message = ""

    if request.method == "POST":
        # "os" is the name of the dropdown in templates/index.html.
        submitted_os = request.form.get("os", "")
        if submitted_os in OS_CHOICES:
            selected_os = submitted_os

        # Read the three optional textareas.
        for field, _ in FILE_FIELDS:
            file_values[field] = request.form.get(field, "")

        # Keep only the files that actually contain text, and label each one
        # clearly so Gemini knows which file it is looking at.
        filled_files = []
        for field, label in FILE_FIELDS:
            text = file_values[field].strip()
            if text:
                filled_files.append(f"--- {label} ---\n{text}")

        if not filled_files:
            error_message = (
                "Please paste at least one file — README.md, requirements.txt, "
                "or package.json — and try again."
            )
        else:
            api_key = get_api_key()

            # Only reject a truly empty key. Any non-empty value is passed
            # straight to Gemini, so the key is never filtered out by a
            # placeholder comparison or any other extra check.
            if not api_key:
                error_message = (
                    "No API key was found. Add API_KEY to the .env file in the "
                    "same folder as app.py, then try again."
                )
            else:
                prompt = build_prompt(selected_os, "\n\n".join(filled_files))

                try:
                    client = genai.Client(api_key=api_key)
                    response = client.models.generate_content(
                        model=MODEL_NAME,
                        contents=prompt,
                    )
                    generated_commands = (response.text or "").strip()

                    if not generated_commands:
                        error_message = (
                            "The AI service returned an empty response. Please try again."
                        )
                except Exception:
                    # Catch SDK, network, and API errors. Do not show raw error
                    # details or the API key to the user.
                    error_message = (
                        "The AI service could not generate your setup steps. "
                        "Check your API key and internet connection, then try again."
                    )

    return render_template(
        "index.html",
        os_choices=OS_CHOICES,
        selected_os=selected_os,
        readme_text=file_values["readme_text"],
        requirements_text=file_values["requirements_text"],
        package_text=file_values["package_text"],
        generated_commands=generated_commands,
        error_message=error_message,
    )


if __name__ == "__main__":
    # debug=True reloads the server automatically during local development.
    app.run(debug=True)
