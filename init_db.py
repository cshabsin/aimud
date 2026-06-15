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

from django.contrib.auth import get_user_model
from evennia.server.initial_setup import handle_setup
from evennia.server.models import ServerConfig

def init():
    print("Checking superuser status...")
    User = get_user_model()
    if not User.objects.filter(id=1).exists():
        print("Creating superuser 'admin'...")
        User.objects.create_superuser('admin', 'admin@example.com', 'password123')
        print("Superuser created successfully.")
    else:
        print("Superuser already exists.")

    print("Checking initial setup status...")
    last_step = ServerConfig.objects.conf("last_initial_setup_step")
    print(f"Last initial setup step: {last_step}")
    if last_step != "done":
        print("Running Evennia initial database population...")
        
        # Prevent initial_setup from attempting to reset a non-existent portal process
        from django.conf import settings
        settings.TEST_ENVIRONMENT = True
        
        handle_setup(last_step=last_step)
        print("Evennia database objects populated successfully.")
    else:
        print("Evennia database objects already populated.")

if __name__ == "__main__":
    init()
