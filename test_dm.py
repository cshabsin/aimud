import os
import sys

# Add mygame directory to python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "mygame"))

# Set Django settings module
os.environ["DJANGO_SETTINGS_MODULE"] = "server.conf.settings"

import django
django.setup()

import evennia
evennia._init(portal_mode=False)

from evennia.utils.create import create_object
from commands.command import CmdNoMatch
from twisted.internet import reactor

def run_test():
    print("Initializing test entities...")
    
    # 1. Create a clean test room and character
    # We clean up any previous test room to avoid duplicates
    from evennia.objects.models import ObjectDB
    ObjectDB.objects.filter(db_key__in=["Test Vault Lobby", "TestPlayer"]).delete()
    
    room = create_object("typeclasses.rooms.Room", key="Test Vault Lobby")
    room.db.desc = "A dusty vault lobby with decaying concrete walls and rusted computer terminals."
    
    char = create_object("typeclasses.characters.Character", key="TestPlayer", location=room)
    
    # 2. Mock message outputs so we see what the MUD would output
    test_dm_finished = False

    def mock_msg(text, **kwargs):
        nonlocal test_dm_finished
        print(f"\n[PLAYER OUTPUT] {text}")
        # Stop reactor after any message that resolves the action
        # (i.e. not the initial "You try to..." message which has '|y')
        if "|y" not in text and not test_dm_finished:
            test_dm_finished = True
            # Let the mutations run, then exit
            reactor.callLater(2.0, stop_test, room, char)

    def mock_room_msg(text, **kwargs):
        print(f"\n[ROOM OUTPUT] {text}")

    char.msg = mock_msg
    room.msg_contents = mock_room_msg

    # 3. Instantiate and run our custom command fallback
    cmd = CmdNoMatch()
    cmd.caller = char
    cmd.raw_string = "search the decayed computer terminal for electronic scrap"
    cmd.args = ""

    print(f"Triggering unrecognized command: '{cmd.raw_string}'")
    cmd.func()

def stop_test(room, char):
    print("\n--- Testing World Mutations ---")
    print(f"Room Contents: {[obj.key for obj in room.contents]}")
    print(f"Player Inventory: {[obj.key for obj in char.contents]}")
    print(f"Room Exits: {[x.key for x in room.exits]}")
    
    # Clean up test database records
    room.delete()
    char.delete()
    
    print("\n[SUCCESS] DM verification completed.")
    try:
        reactor.stop()
    except Exception:
        pass

if __name__ == "__main__":
    reactor.callWhenRunning(run_test)
    reactor.run()
