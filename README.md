# ArrayLab — Dynamic Array Simulator (Web Edition)

A browser-based version of the original Python/Tkinter ArrayLab mini project, built with Streamlit.

## Features

- Insert an element at any valid index
- Append an element to the end
- Delete an element by index
- Search for a value
- Display and reset the array
- Visualize occupied and unused capacity slots
- Show size, capacity, free slots, resize count, and operation history
- Automatically double capacity when the array becomes full

## Run locally

Python 3.11 or newer is required by the pinned Streamlit release.

```bash
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and start the app:

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`.

## Deploy free using Streamlit Community Cloud

1. Create a GitHub repository (for example, `arraylab-dynamic-array`).
2. Upload `streamlit_app.py`, `requirements.txt`, and optionally this README to the repository's root folder.
3. Open <https://share.streamlit.io/> and sign in with GitHub.
4. Choose **Create app** / **Deploy an app**.
5. Select your repository, branch (usually `main`), and main file path `streamlit_app.py`.
6. Click **Deploy**. Streamlit will build the app and provide a public `*.streamlit.app` URL.

When you push later changes to the connected GitHub repository, Community Cloud updates the deployed app automatically.

## Important

The original `mini project (1).py` is a Tkinter desktop GUI. This web edition preserves its dynamic-array operations and educational behavior, but uses Streamlit controls and browser rendering instead of Tkinter widgets.
