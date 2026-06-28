import requests
import json

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"

def analyze_supply_chain_text(text: str) -> dict:
    """Sends normalized text to local Ollama and enforces a JSON structured return schema."""
    
    prompt = f"""
    You are an expert economic and supply chain intelligence agent.
    Analyze the text provided below and output a strictly formatted JSON object.
    Do not include any chat commentary or conversational prose outside the valid JSON block.

    The expected JSON output schema MUST be:
    {{
      "summary": "A high-level summary of the structural document context.",
      "entities": ["Array of companies, countries, suppliers, or major products mentioned."],
      "risks": ["Identified operational, geopolitical, environmental, or financial disruptions."],
      "supply_chain": ["Documented logistical relationships, source origins, or network dependencies."],
      "key_insights": ["Strategic takeaways or proactive macro recommendations."],
      "risk_level": "LOW or MEDIUM or HIGH"
    }}

    Text to Analyze:
    {text}
    """

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=90)
        if response.status_code == 200:
            response_json = response.json()
            raw_response_text = response_json.get("response", "{}")
            return json.loads(raw_response_text)
        else:
            return {"summary": "Error: Local Ollama instance returned non-200 status.", "entities": [], "risks": [], "supply_chain": [], "key_insights": [], "risk_level": "HIGH"}
    except Exception as e:
        return {"summary": f"Error: Local LLM routing failed ({str(e)}). Ensure Ollama is running.", "entities": [], "risks": [], "supply_chain": [], "key_insights": [], "risk_level": "HIGH"}