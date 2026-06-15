import sys
import os

# Add mygame directory to python path so we can import server.conf.ollama_client
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "mygame"))

# Configure a minimal Django settings configuration so we can run outside Evennia
from django.conf import settings

if not settings.configured:
    settings.configure(
        OLLAMA_URL="http://127.0.0.1:11434",
        OLLAMA_MODEL="gemma4:26b"
    )

from server.conf.ollama_client import async_chat
from twisted.internet import reactor

def run_test():
    print("Testing connection to Ollama...")
    print(f"URL: {settings.OLLAMA_URL}")
    print(f"Model: {settings.OLLAMA_MODEL}")
    
    messages = [
        {"role": "system", "content": "You are a helpful MUD test engine. Be brief."},
        {"role": "user", "content": "Hello! Confirm that you can hear me by saying 'Ollama is online!'"}
    ]
    
    d = async_chat(messages)
    
    def on_success(response):
        print("\n[SUCCESS] Ollama responded:")
        print(f"Response: {response}")
        reactor.stop()
        
    def on_failure(failure):
        print("\n[FAILURE] Failed to get response from Ollama:")
        print(failure.getTraceback())
        reactor.stop()
        sys.exit(1)
        
    d.addCallback(on_success)
    d.addErrback(on_failure)

if __name__ == "__main__":
    reactor.callWhenRunning(run_test)
    reactor.run()
