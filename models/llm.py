"""
Groq LLM Alternative - Free, Fast, No Quota Limits

Get API key: https://console.groq.com/keys
Models: mixtral-8x7b-32768 (free), llama-2-70b-chat

Advantage: Free tier with high rate limits (30 req/min)
"""

import time
from groq import Groq

# Rate limiting
last_request_time = 0
MIN_INTERVAL = 1  # 1 second between requests for safety

def configure_groq(api_key):
    """Configure Groq API"""
    return Groq(api_key=api_key)

def rate_limit():
    """Enforce rate limiting"""
    global last_request_time
    current_time = time.time()
    time_since_last = current_time - last_request_time
    
    if time_since_last < MIN_INTERVAL:
        sleep_time = MIN_INTERVAL - time_since_last
        time.sleep(sleep_time)
    
    last_request_time = time.time()

def generate_response_groq(prompt, api_key):
    """Generate response using Groq (free alternative)"""
    try:
        rate_limit()
        
        client = configure_groq(api_key)
        
        message = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="mixtral-8x7b-32768",  # Free model
            temperature=0.7,
            max_tokens=1024,
        )
        
        return message.choices[0].message.content
    
    except Exception as e:
        error_msg = str(e)
        
        if "rate_limit" in error_msg.lower():
            return "⚠️ Rate limit hit. Please wait a moment and try again."
        elif "authentication" in error_msg.lower():
            return "❌ Invalid Groq API key. Get one at: https://console.groq.com/keys"
        else:
            return f"❌ Error: {error_msg[:200]}"

# Available free models
FREE_MODELS = {
    "mixtral-8x7b-32768": "Fast, powerful (Recommended)",
    "llama-2-70b-chat": "Accurate, detailed",
}