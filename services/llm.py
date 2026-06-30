import requests
import json

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3:latest"


def analyze_supply_chain_text(text: str) -> dict:
    """Sends normalized text to local Ollama and enforces the complete full-version schema."""

    prompt = f"""
    You are an expert economic and supply chain intelligence agent.
    Analyze the text provided below and output a strictly formatted JSON object.
    Do not include any chat commentary or conversational prose outside the valid JSON block.

    The expected JSON output schema MUST be exactly:
    {{
      "summary": "A high-level executive summary of the document context.",
      "entities": ["General organizations, organizations, or commodities mentioned"],
      "countries": ["Specific countries or geographic locations involved"],
      "companies": ["Specific company names or brands mentioned"],
      "products": ["Specific items, products, or materials mentioned"],
      "economic_indicators": ["Mentioned financial rates, inflation, metrics, or trade volumes"],
      "supply_chain": ["Documented relationships like Supplier -> Manufacturer, Importer -> Exporter, or Company -> Product"],
      "risks": ["Identified operational threats, price fluctuations, shortages, or transport delays"],
      "recommendations": ["Actionable, strategic next steps for mitigating the logged risks"],
      "risk_level": "LOW or MEDIUM or HIGH"
    }}

    Text to Analyze:
    {text}
    """

    payload = {"model": MODEL_NAME, "prompt": prompt, "stream": False, "format": "json"}

    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=90)
        if response.status_code == 200:
            return json.loads(response.json().get("response", "{}"))
        else:
            return {
                "summary": "Error: Local Ollama instance returned non-200 status.",
                "risk_level": "HIGH",
            }
    except Exception as e:
        return {
            "summary": f"Error: Local LLM routing failed ({str(e)}).",
            "risk_level": "HIGH",
        }
