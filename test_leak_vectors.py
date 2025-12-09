# Test Vectors for GitHub Secret Scanner
# DO NOT COMMIT REAL SECRETS. THESE ARE FAKE DUMMY KEYS.

def connect_to_openai():
    # OpenAI Pattern: sk-[20+ chars]
    api_key = "sk-7n83h27x928374h293847293847239847" 
    print(f"Connecting with {api_key}")

def connect_to_gemini():
    # Gemini Pattern: AIza[35 chars] = Total 39
    # Example: AIzaSyD-7n83h27x928374h29384729384723AB
    google_key = "AIzaSyD-7n83h27x928374h29384729384723AB"
    return google_key

def db_config():
    # Generic Password Pattern
    config = {
        "user": "admin",
        "password": "SuperSecretPassword123!",
        "host": "localhost"
    }
    
def aws_connect():
    # AWS Access Key Pattern: AKIA[16 chars]
    access_id = "AKIAIOSFODNN7EXAMPLE" 
    secret = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

# Private Key Block
rsa_key = """
-----BEGIN RSA PRIVATE KEY-----
MIIEpQIBAAKCAQEA3Tz2mr7SZiAMfQyuvBjM9Oi..
...
-----END RSA PRIVATE KEY-----
"""
