"""
Commands

Commands describe the input the account can do to the game.

"""

from evennia.commands.command import Command as BaseCommand

# from evennia import default_cmds


class Command(BaseCommand):
    """
    Base command (you may see this if a child command had no help text defined)

    Note that the class's `__doc__` string is used by Evennia to create the
    automatic help entry for the command, so make sure to document consistently
    here. Without setting one, the parent's docstring will show (like now).

    """

    # Each Command class implements the following methods, called in this order
    # (only func() is actually required):
    #
    #     - at_pre_cmd(): If this returns anything truthy, execution is aborted.
    #     - parse(): Should perform any extra parsing needed on self.args
    #         and store the result on self.
    #     - func(): Performs the actual work.
    #     - at_post_cmd(): Extra actions, often things done after
    #         every command, like prompts.
    #
    pass


# -------------------------------------------------------------
#
# The default commands inherit from
#
#   evennia.commands.default.muxcommand.MuxCommand.
#
# If you want to make sweeping changes to default commands you can
# uncomment this copy of the MuxCommand parent and add
#
#   COMMAND_DEFAULT_CLASS = "commands.command.MuxCommand"
#
# to your settings file. Be warned that the default commands expect
# the functionality implemented in the parse() method, so be
# careful with what you change.
#
# -------------------------------------------------------------

# from evennia.utils import utils
#
#
# class MuxCommand(Command):
#     """
#     This sets up the basis for a MUX command. The idea
#     is that most other Mux-related commands should just
#     inherit from this and don't have to implement much
#     parsing of their own unless they do something particularly
#     advanced.
#
#     Note that the class's __doc__ string (this text) is
#     used by Evennia to create the automatic help entry for
#     the command, so make sure to document consistently here.
#     """
#     def has_perm(self, srcobj):
#         """
#         This is called by the cmdhandler to determine
#         if srcobj is allowed to execute this command.
#         We just show it here for completeness - we
#         are satisfied using the default check in Command.
#         """
#         return super().has_perm(srcobj)
#
#     def at_pre_cmd(self):
#         """
#         This hook is called before self.parse() on all commands
#         """
#         pass
#
#     def at_post_cmd(self):
#         """
#         This hook is called after the command has finished executing
#         (after self.func()).
#         """
#         pass
#
#     def parse(self):
#         """
#         This method is called by the cmdhandler once the command name
#         has been identified. It creates a new set of member variables
#         that can be later accessed from self.func() (see below)
#
#         The following variables are available for our use when entering this
#         method (from the command definition, and assigned on the fly by the
#         cmdhandler):
#            self.key - the name of this command ('look')
#            self.aliases - the aliases of this cmd ('l')
#            self.permissions - permission string for this command
#            self.help_category - overall category of command
#
#            self.caller - the object calling this command
#            self.cmdstring - the actual command name used to call this
#                             (this allows you to know which alias was used,
#                              for example)
#            self.args - the raw input; everything following self.cmdstring.
#            self.cmdset - the cmdset from which this command was picked. Not
#                          often used (useful for commands like 'help' or to
#                          list all available commands etc)
#            self.obj - the object on which this command was defined. It is often
#                          the same as self.caller.
#
#         A MUX command has the following possible syntax:
#
#           name[ with several words][/switch[/switch..]] arg1[,arg2,...] [[=|,] arg[,..]]
#
#         The 'name[ with several words]' part is already dealt with by the
#         cmdhandler at this point, and stored in self.cmdname (we don't use
#         it here). The rest of the command is stored in self.args, which can
#         start with the switch indicator /.
#
#         This parser breaks self.args into its constituents and stores them in the
#         following variables:
#           self.switches = [list of /switches (without the /)]
#           self.raw = This is the raw argument input, including switches
#           self.args = This is re-defined to be everything *except* the switches
#           self.lhs = Everything to the left of = (lhs:'left-hand side'). If
#                      no = is found, this is identical to self.args.
#           self.rhs: Everything to the right of = (rhs:'right-hand side').
#                     If no '=' is found, this is None.
#           self.lhslist - [self.lhs split into a list by comma]
#           self.rhslist - [list of self.rhs split into a list by comma]
#           self.arglist = [list of space-separated args (stripped, including '=' if it exists)]
#
#           All args and list members are stripped of excess whitespace around the
#           strings, but case is preserved.
#         """
#         raw = self.args
#         args = raw.strip()
#
#         # split out switches
#         switches = []
#         if args and len(args) > 1 and args[0] == "/":
#             # we have a switch, or a set of switches. These end with a space.
#             switches = args[1:].split(None, 1)
#             if len(switches) > 1:
#                 switches, args = switches
#                 switches = switches.split('/')
#             else:
#                 args = ""
#                 switches = switches[0].split('/')
#         arglist = [arg.strip() for arg in args.split()]
#
#         # check for arg1, arg2, ... = argA, argB, ... constructs
#         lhs, rhs = args, None
#         lhslist, rhslist = [arg.strip() for arg in args.split(',')], []
#         if args and '=' in args:
#             lhs, rhs = [arg.strip() for arg in args.split('=', 1)]
#             lhslist = [arg.strip() for arg in lhs.split(',')]
#             rhslist = [arg.strip() for arg in rhs.split(',')]
#
#         # save to object properties:
#         self.raw = raw
#         self.switches = switches
#         self.args = args.strip()
#         self.arglist = arglist
#         self.lhs = lhs
#         self.lhslist = lhslist
#         self.rhs = rhs
#         self.rhslist = rhslist
#
#         # if the class has the account_caller property set on itself, we make
#         # sure that self.caller is always the account if possible. We also create
#         # a special property "character" for the puppeted object, if any. This
#         # is convenient for commands defined on the Account only.
#         if hasattr(self, "account_caller") and self.account_caller:
#             if utils.inherits_from(self.caller, "evennia.objects.objects.DefaultObject"):
#                 # caller is an Object/Character
#                 self.character = self.caller
#                 self.caller = self.caller.account
#             elif utils.inherits_from(self.caller, "evennia.accounts.accounts.DefaultAccount"):
#                 # caller was already an Account
#                 self.character = self.caller.get_puppet(self.session)
#             else:
#                 self.character = None


class CmdNoMatch(BaseCommand):
    """
    Fallback command handler that catches all unrecognized inputs
    and forwards them to the AI Dungeon Master (Ollama) to narrate
    the result and dynamically mutate the world state.
    """
    key = "__nomatch_command"
    locks = "cmd:all()"
    auto_help = False

    def func(self):
        caller = self.caller
        player_action = self.raw_string.strip()

        # 1. Retrieve the local game context
        room = caller.location
        if not room:
            caller.msg("You are floating in the void. You cannot act here.")
            return

        room_name = room.key
        room_desc = room.db.desc or room.desc or "A featureless room."
        
        # Exits, items, and characters in the current room
        room_exits = ", ".join([x.key for x in room.exits]) or "None"
        room_items = ", ".join([obj.key for obj in room.contents if not obj.has_account]) or "None"
        room_characters = ", ".join([obj.key for obj in room.contents if obj.has_account and obj != caller]) or "None"
        
        player_name = caller.key
        player_inventory = ", ".join([obj.key for obj in caller.contents]) or "Empty"

        # 2. Fetch theme variables from settings (with defaults)
        from django.conf import settings
        world_theme = getattr(settings, "WORLD_THEME", "Generic text adventure")
        world_laws = getattr(settings, "WORLD_LAWS", "Standard physical rules apply.")
        world_tone = getattr(settings, "WORLD_TONE", "Neutral narrative voice.")

        # 3. Inform the player that their creative action is being evaluated
        caller.msg(f"|yYou try to: {player_action}...|n")

        # 4. Construct the prompt for Ollama
        system_instruction = (
            "You are the Dungeon Master (DM) for an AI-assisted MUD (Multi-User Dungeon).\n"
            "Your job is to decide what happens when a player attempts an action and narrate the outcome.\n"
            f"Active Game Setting/Theme: {world_theme}\n"
            f"Physical Laws/Constraints: {world_laws}\n"
            f"Narrative Tone: {world_tone}\n\n"
            "CRITICAL: Keep your thinking/reasoning phase extremely brief (maximum 2 sentences). "
            "Do not repeat the prompt details or variables. Think quickly, then output the JSON.\n\n"
            "You must respond ONLY with a valid JSON object matching the requested schema. "
            "Do not include markdown tags like ```json or any other text before/after the JSON.\n\n"
            "JSON SCHEMA:\n"
            "{\n"
            '  "narrative_response": "A 2-4 sentence description of the outcome written in the active tone.",\n'
            '  "mutations": [\n'
            '    {\n'
            '      "action": "create_item | create_exit | msg_room | change_room_description | damage_player",\n'
            '      "name": "string (optional, name of item to spawn)",\n'
            '      "description": "string (optional, description of item or room description)",\n'
            '      "location": "inventory | room (optional, for create_item, default is room)",\n'
            '      "direction": "string (optional, direction of exit, e.g., vent, hatch, north)",\n'
            '      "destination_room_name": "string (optional, name of room to connect exit to)",\n'
            '      "destination_room_description": "string (optional, description of the connected room)",\n'
            '      "text": "string (optional, message for other players in the room)",\n'
            '      "amount": 10\n'
            '    }\n'
            '  ]\n'
            "}"
        )

        user_content = (
            f"Current Location: {room_name}\n"
            f"Location Description: {room_desc}\n"
            f"Visible Exits: {room_exits}\n"
            f"Items on Floor: {room_items}\n"
            f"Other People Present: {room_characters}\n\n"
            f"Player: {player_name}\n"
            f"Player Inventory: {player_inventory}\n\n"
            f"Attempted Action: {player_action}"
        )

        messages = [
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": user_content}
        ]

        # 5. Call the async client
        from server.conf.ollama_client import async_chat
        
        d = async_chat(messages, format_json=True)

        def handle_success(data):
            try:
                # Narrate output to the caller
                narrative = data.get("narrative_response", "Nothing seems to happen.")
                caller.msg(f"\n{narrative}")

                # Process mutations (supporting both nested lists and flat key structures)
                mutations = data.get("mutations", [])
                if not isinstance(mutations, list):
                    mutations = []

                # Parse flat keys like mutations-1: "create_item", mutations-1-name: "scrap"
                flat_muts = {}
                for key, val in data.items():
                    if key.startswith("mutations-"):
                        parts = key.split("-")
                        if len(parts) >= 2:
                            idx = parts[1]
                            if idx not in flat_muts:
                                flat_muts[idx] = {}
                            if len(parts) == 2:
                                flat_muts[idx]["action"] = val
                            elif len(parts) == 3:
                                flat_muts[idx][parts[2]] = val

                for idx, mut_dict in sorted(flat_muts.items(), key=lambda x: x[0]):
                    if "action" in mut_dict:
                        mutations.append(mut_dict)

                self._apply_mutations(mutations)
            except Exception as e:
                caller.msg(f"\n|rThe world flickers for a moment, but your actions yield no effect. (Error: {e})|n")

        def handle_failure(failure):
            print(f"\n[AI DM FAILURE TRACEBACK]:\n{failure.getTraceback()}\n")
            caller.msg("\n|rYou try to do that, but you feel a wave of uncertainty and nothing happens. (Ollama timeout/offline)|n")
            # We don't raise here, we just consume the error gracefully for MUD players

        d.addCallback(handle_success)
        d.addErrback(handle_failure)

    def _apply_mutations(self, mutations):
        """
        Helper method to execute world changes generated by the AI.
        """
        from evennia.utils.create import create_object

        caller = self.caller
        room = caller.location

        for mut in mutations:
            action = mut.get("action")
            if not action:
                continue

            if action == "create_item":
                name = mut.get("name", "mystery object")
                desc = mut.get("description", "A strange item created by the world engine.")
                location_type = mut.get("location", "room")
                
                dest = caller if location_type == "inventory" else room
                item = create_object("typeclasses.objects.Object", key=name, location=dest)
                item.db.desc = desc
                
                if location_type == "inventory":
                    caller.msg(f"|g[You found: {name}]|n")
                else:
                    room.msg_contents(f"|gA {name} appears on the floor.|n")

            elif action == "create_exit":
                direction = mut.get("direction", "exit").lower().strip()
                dest_name = mut.get("destination_room_name", "New Room")
                dest_desc = mut.get("destination_room_description", "A newly generated area.")

                # Check if exit already exists to prevent duplicate navigation paths
                existing_exit = [x for x in room.exits if x.key == direction]
                if existing_exit:
                    continue

                # 1. Create the destination room
                new_room = create_object("typeclasses.rooms.Room", key=dest_name)
                new_room.db.desc = dest_desc

                # 2. Create the outbound exit
                create_object("typeclasses.exits.Exit", key=direction, location=room, destination=new_room)
                room.msg_contents(f"|yA new path opens up leading {direction}: {dest_name}.|n")

                # 3. Create a return exit automatically
                opposites = {
                    "north": "south", "south": "north",
                    "east": "west", "west": "east",
                    "up": "down", "down": "up",
                    "in": "out", "out": "in"
                }
                return_dir = opposites.get(direction, "back")
                create_object("typeclasses.exits.Exit", key=return_dir, location=new_room, destination=room)

            elif action == "msg_room":
                text = mut.get("text")
                if text:
                    room.msg_contents(text, exclude=[caller])

            elif action == "change_room_description":
                desc = mut.get("description")
                if desc:
                    room.db.desc = desc
                    room.msg_contents("|wThe room's environment permanently shifts...|n")

            elif action == "damage_player":
                amount = mut.get("amount", 0)
                # Evennia default characters do not have a built-in health trait out of the box,
                # but we can track it as a db attribute.
                if amount > 0:
                    current_health = getattr(caller.db, "health", 100)
                    new_health = max(0, current_health - amount)
                    caller.db.health = new_health
                    caller.msg(f"|rYou take {amount} damage! (Health: {new_health}/100)|n")
                    if new_health <= 0:
                        caller.msg("|rYou have collapsed from exhaustion/damage!|n")
                        # Reset health back to 100 for gameplay simplicity
                        caller.db.health = 100

