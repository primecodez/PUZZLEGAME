Running the project in GitHub Codespaces / VS Code

Prerequisites
- Python 3.10+ (the Codespace devcontainer already provides Python in most setups)
- Recommended: the official VS Code Python extension

Quick setup (run in the Codespace terminal)

1. Install system packages required for building or running `pygame` (may already be present):

```bash
sudo apt update
sudo apt install -y build-essential libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev libportmidi-dev libjpeg-dev libfreetype6-dev libpng-dev
```

2. Install Python dependencies:

```bash
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

3. Run the game (launches in the integrated terminal):

```bash
python3 jigsaw_project/main.py
```

4. Run tests:

```bash
pytest -q
```

VS Code conveniences
- Use the Run view (F5) and choose "Run Jigsaw" to launch the game via `launch.json`.
- Use `Terminal -> Run Task... -> Install Requirements` to install deps, or `Run Tests` to run tests.

Notes
- If installing `pygame` with pip fails due to missing system libs, install the apt packages listed above and retry.
- The project falls back to a text-mode loop if `pygame` isn't importable, but image slicing and rendering require `pygame` for full gameplay.
