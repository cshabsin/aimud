# AI-Assisted MUD (Evennia + Ollama)

This is an AI-assisted MUD (Multi-User Dungeon) powered by the **Evennia** framework, connected to a local **Ollama** instance running a Gemma model (e.g. `gemma4:26b`), with optional support for a Discord bot relay.

The unique aspect of this MUD is its **AI Dungeon Master / World Engine** backend, which dynamically generates room descriptions, creates exits, spawns items, and narrates creative player actions on the fly based on a parameterized setting/theme.

---

## Prerequisites

- **Python 3.14.x** (installed on the host system)
- **Ollama** running locally on default port:
  - Host/Port: `http://127.0.0.1:11434`
  - Model: `gemma4:26b` (or other loaded models like `gemma2`, `llama3`, etc.)

---

## Installation & Setup

We use a Python virtual environment to manage dependencies locally. Because the system's Python installation might lack `ensurepip`, we bootstrap pip manually.

### 1. Set Up Virtual Environment & Dependencies
If not already set up:
```bash
# Create the environment without pip (to bypass missing ensurepip)
python3 -m venv .venv --without-pip

# Activate the virtual environment
source .venv/bin/activate

# Bootstrap the latest pip inside it
curl -sS https://bootstrap.pypa.io/get-pip.py | python3

# Install Evennia and Twisted async client requirements
pip install evennia treq
```

### 2. Initialize the Game Database
Before running the game for the first time, you must activate the virtual environment and run the database migrations:
```bash
# Activate the virtual environment
source .venv/bin/activate

# Initialize database
cd mygame
evennia migrate
```

### 3. Create a Superuser / Administrator
During the migration or immediately after, create a MUD administrator account:
```bash
evennia createuser
```
Follow the prompts to enter a username and password (email is optional).

---

## Running the Server

First, ensure your virtual environment is active:
```bash
# From the project root directory:
source .venv/bin/activate
```

To start the MUD server:
```bash
cd mygame
evennia start
```

- **Telnet Client:** Connect to `localhost` on port `4000`.
- **Web Client (Browser):** Open `http://localhost:4001` in your browser for the default Evennia HTML5 web client interface.

To stop the server:
```bash
evennia stop
```

---

## Dynamic Theme Configuration

You can change the setting of the entire game by editing `mygame/server/conf/settings.py`. Look for the following settings:

```python
# Ollama config
OLLAMA_URL = "http://127.0.0.1:11434"
OLLAMA_MODEL = "gemma4:26b"

# Active Theme
WORLD_THEME = "Overgrown Post-Apocalyptic Vault"
WORLD_LAWS = "Technology is retro-futuristic and failing, magic does not exist, resources are extremely scarce, nature is reclaimimg the concrete."
WORLD_TONE = "Desolate, mysterious, slightly decaying, with dark retro-tech humor."
```

Presets for other themes are commented out in `mygame/server/conf/settings.py` for easy swapping (such as *Deep-Space Mining Station* and *Gothic Ruined Tower*). After changing settings, reload the server in-game using the `reload` command.
