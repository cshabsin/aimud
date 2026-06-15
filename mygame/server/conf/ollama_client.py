import json
import treq
from django.conf import settings
from twisted.internet import defer

def async_chat(messages, format_json=False):
    """
    Sends a list of messages to the local Ollama API asynchronously.
    Returns a Deferred resolving to the response text (or JSON dict if format_json is True).
    
    Args:
        messages (list): List of message dictionaries, e.g. [{"role": "user", "content": "hi"}]
        format_json (bool): If True, requests JSON output from Ollama and parses the result.
        
    Returns:
        Deferred: Resolves to the response content (str or dict).
    """
    # Load configuration from settings, defaulting to local config if missing
    ollama_url = getattr(settings, "OLLAMA_URL", "http://127.0.0.1:11434")
    ollama_model = getattr(settings, "OLLAMA_MODEL", "gemma4:26b")
    
    url = f"{ollama_url.rstrip('/')}/api/chat"
    
    payload = {
        "model": ollama_model,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.7,
            "num_predict": 1200,  # Prevent infinite token repetition loops
        }
    }
    
    # We do not pass payload["format"] = "json" to Ollama.
    # Enforcing JSON via Ollama's sampler can cause grammar lockups and repetition loops in reasoning models.
    # Instead, we prompt the model to write JSON and parse the outermost braces programmatically.
        
    headers = {
        b"Content-Type": [b"application/json"]
    }
    
    # Treq.post returns a Deferred resolving to a Response object
    d = treq.post(
        url.encode('utf-8'),
        data=json.dumps(payload).encode('utf-8'),
        headers=headers,
        timeout=60.0  # Generous timeout for local LLMs
    )
    
    def handle_response(response):
        if response.code != 200:
            raise Exception(f"Ollama returned HTTP error status: {response.code}")
        return treq.json_content(response)
        
    def extract_content(json_data):
        print(f"\n[RAW OLLAMA RESPONSE]:\n{json.dumps(json_data, indent=2)}\n")
        content = ""
        try:
            content = json_data["message"]["content"]
            if format_json:
                # Find the outermost JSON curly braces in the text response
                content_str = content.strip()
                start = content_str.find("{")
                end = content_str.rfind("}")
                if start == -1 or end == -1 or end < start:
                    raise Exception("Outer curly braces not found in text.")
                json_str = content_str[start:end+1]
                return json.loads(json_str)
            return content
        except Exception as e:
            raise Exception(f"Ollama returned invalid JSON content: {e}. Raw content: {content}")
            
    d.addCallback(handle_response)
    d.addCallback(extract_content)
    return d
