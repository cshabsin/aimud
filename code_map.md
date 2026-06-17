# AI-Assisted MUD Codebase Map

This document describes the structure of the AI-assisted MUD codebase, the roles of key files, and the control flow when a player types a command.

---

## Directory Structure

```
aimud/
├── .venv/                      # Python virtual environment
├── mygame/                     # Evennia project root
│   ├── commands/
│   │   ├── command.py          # Custom MUD command definitions (includes CmdNoMatch)
│   │   └── default_cmdsets.py  # MUD command sets registration
│   ├── server/
│   │   └── conf/
│   │       ├── settings.py     # Public MUD settings (active theme & presets)
│   │       ├── secret_settings.py # Secret keys & Discord placeholders
│   │       └── ollama_client.py   # Async Ollama client using Twisted treq
│   └── typeclasses/            # Game entities (rooms, characters, etc.)
├── README.md                   # Project overview & running instructions
├── code_map.md                 # This file
├── init_db.py                  # Programmatic database seeder
└── test_dm.py                  # Standalone Twisted simulation test runner
```

---

## Key Files & Responsibilities

### 1. `mygame/server/conf/ollama_client.py`
- **Purpose**: Connects to the local Ollama REST API asynchronously using the Twisted-friendly `treq` library.
- **Key Logic**:
  - `async_chat(messages, format_json=True)`: Posts payload containing model, context history, and temperature parameters to the Ollama `/api/chat` endpoint.
  - **JSON Parser**: Bypasses the strict Ollama `format: "json"` constraint to avoid sampler-level grammar lockups and infinite repetition loops. Instead, it extracts the outermost braces `{ ... }` from the model's text response and parses them using standard Python `json.loads`.
  - **Safeguards**: Sets `num_predict: 1200` to prevent runaway generation, and a Twisted network timeout of `60` seconds.

### 2. `mygame/commands/command.py` (`CmdNoMatch`)
- **Purpose**: Handles unrecognized inputs (creative player actions) and coordinates the AI DM logic.
- **Key Logic**:
  - `func()`: Gathers local MUD environment context (room name, exits, visible items, other characters, player inventory) and queries settings (`WORLD_THEME`, `WORLD_LAWS`, `WORLD_TONE`) to construct the system prompt. Calls `async_chat`.
  - `handle_success(data)`: Captures the JSON response from Ollama, prints the story narration to the player, and extracts world mutations.
  - `_apply_mutations(mutations)`: Processes and executes mutations:
    - `create_item`: Spawns a physical MUD item on the floor or in the player's inventory.
    - `create_exit`: Builds a new room, links it via the new exit (e.g. `climb up the vent`), and automatically creates a return exit back to the previous room.
    - `msg_room`: Relays descriptions of actions to other players in the same room.
    - `change_room_description`: Alters the permanent description of the current room.
    - `damage_player`: Deducts health points if the action causes injury.

### 3. `init_db.py`
- **Purpose**: Automates database setup for local development.
- **Key Logic**: Bootstraps Django and calls Evennia's internal `_init` routine. It programmatically creates the Django superuser (`admin`) and triggers the `initial_setup` sequence to populate the database tables with default rooms (Limbo `#2`) and system channels, avoiding interactive console prompts.

---

## Control Flow Diagram

Below is a visualization of the control flow when a player attempts a custom action (e.g., `open the rusty vent`):

```mermaid
sequenceDiagram
    autonumber
    actor Player as Player Character
    participant MUD as MUD CmdSet Handler
    participant Cmd as CmdNoMatch (command.py)
    participant Client as ollama_client.py
    participant Ollama as Ollama Daemon (RTX 5090)
    participant DB as SQLite DB (evennia.db3)

    Player->>MUD: Types: "open the rusty vent"
    Note over MUD: Command parser finds no match.<br/>Falls back to __nomatch_command.
    MUD->>Cmd: Invokes CmdNoMatch.func()
    Cmd->>DB: Gathers room description, items, exits, player inventory
    Cmd->>Cmd: Compiles prompt using settings.WORLD_THEME/LAWS/TONE
    Cmd->>Player: Prints: "You try to: open the rusty vent..."
    Cmd->>Client: Calls async_chat(messages, format_json=True)
    Client->>Ollama: Asynchronous HTTP POST (timeout=60s)
    Note over Ollama: Processes prompt and generates JSON response.<br/>(e.g., narrative + create_exit mutation)
    Ollama-->>Client: Returns HTTP 200 payload
    Client->>Client: extract_content() matches outer braces & decodes JSON
    Client-->>Cmd: Resolves Twisted Deferred with JSON data
    Cmd->>Player: Prints narrative story response
    Cmd->>DB: Executes mutations (spawns new room "Air Duct" and connects exits)
    Cmd->>Player: Prints: "A new path opens up leading vent: Air Duct."
```
