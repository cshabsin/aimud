r"""
Evennia settings file.

The available options are found in the default settings file found
here:

https://www.evennia.com/docs/latest/Setup/Settings-Default.html

Remember:

Don't copy more from the default file than you actually intend to
change; this will make sure that you don't overload upstream updates
unnecessarily.

When changing a setting requiring a file system path (like
path/to/actual/file.py), use GAME_DIR and EVENNIA_DIR to reference
your game folder and the Evennia library folders respectively. Python
paths (path.to.module) should be given relative to the game's root
folder (typeclasses.foo) whereas paths within the Evennia library
needs to be given explicitly (evennia.foo).

If you want to share your game dir, including its settings, you can
put secret game- or server-specific settings in secret_settings.py.

"""

# Use the defaults from Evennia unless explicitly overridden
from evennia.settings_default import *

######################################################################
# Evennia base server config
######################################################################

# This is the name of your game. Make it catchy!
SERVERNAME = "mygame"


######################################################################
# AI MUD / Ollama Settings
######################################################################
OLLAMA_URL = "http://127.0.0.1:11434"
OLLAMA_MODEL = "gemma4:26b"

# Active MUD Theme Settings
# -------------------------------------------------------------
# You can change the setting/theme of the game below.
# Make sure to reload the MUD server (using the in-game 'reload' command)
# after modifying these parameters.

# Preset 1: Overgrown Post-Apocalyptic Vault (Default Active)
WORLD_THEME = "Overgrown Post-Apocalyptic Vault"
WORLD_LAWS = "Technology is retro-futuristic and failing, magic does not exist, resources are extremely scarce, nature is reclaiming the concrete."
WORLD_TONE = "Desolate, mysterious, slightly decaying, with dark retro-tech humor."

# Preset 2: Deep-Space Mining Station (Commented Out)
# WORLD_THEME = "Deep-Space Mining Station"
# WORLD_LAWS = "Hard science-fiction physics, life support is critical (oxygen leaks, airlocks), high-gravity hazards, heavy industrial mining lasers, no magic."
# WORLD_TONE = "Claustrophobic, industrial, tense, isolating, realistic science-fiction."

# Preset 3: Gothic Ruined Tower (Commented Out)
# WORLD_THEME = "Gothic Ruined Tower"
# WORLD_LAWS = "Ancient high fantasy rules, magic is real but dangerous and volatile, forgotten libraries, decaying stonework, magical relics."
# WORLD_TONE = "Gothic, dark, mysterious, suspenseful, magical whispers in the dark."

# Preset 4: Neon Cyberpunk Slums (Commented Out)
# WORLD_THEME = "Neon Cyberpunk Slums"
# WORLD_LAWS = "High-tech low-life, cybernetic augmentations, intrusive corporate advertisements, street hacking, heavy rain, dense neon alleyways."
# WORLD_TONE = "Gritty, rain-slicked, noir, corporate-dominated, rebellious."


######################################################################
# Settings given in secret_settings.py override those in this file.
######################################################################
try:
    from server.conf.secret_settings import *
except ImportError:
    print("secret_settings.py file not found or failed to import.")
