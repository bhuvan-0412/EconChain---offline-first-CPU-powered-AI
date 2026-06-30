import requests
import json
import os

OLLAMA_BASE_URL = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_API_URL = f"{OLLAMA_BASE_URL}/api/generate"
MODEL_NAME = "qwen2.5:3b"


def check_ollama_status() -> tuple[bool, str]:
    """Pings the local Ollama API to verify it is running and that qwen2.5:3b is pulled."""
    tags_url = f"{OLLAMA_BASE_URL}/api/tags"
    try:
        response = requests.get(tags_url, timeout=5)
        if response.status_code != 200:
            return (
                False,
                f"Ollama returned status code {response.status_code}. Please make sure Ollama is healthy.",
            )

        data = response.json()
        models = data.get("models", [])
        model_names = [m.get("name") for m in models if m.get("name")]

        target_model = MODEL_NAME
        if not any(
            target_model == name
            or name.startswith(target_model + ":")
            or name.startswith(target_model)
            for name in model_names
        ):
            return (
                False,
                f"Model '{target_model}' is not pulled locally. Please run 'ollama pull {target_model}' in your terminal.",
            )

        return True, ""
    except requests.exceptions.RequestException as e:
        return (
            False,
            f"Could not connect to Ollama at {tags_url}. Is Ollama running? (Error: {str(e)})",
        )


def validate_analysis_schema(data: dict) -> bool:
    """Validates that the dictionary matches the expected JSON structure and types."""
    expected_keys = [
        "summary",
        "entities",
        "countries",
        "companies",
        "products",
        "economic_indicators",
        "supply_chain",
        "risks",
        "recommendations",
        "risk_level",
    ]
    # Check that all keys exist
    for key in expected_keys:
        if key not in data:
            return False

    # Check list types
    list_keys = [
        "entities",
        "countries",
        "companies",
        "products",
        "economic_indicators",
        "supply_chain",
        "risks",
        "recommendations",
    ]
    for key in list_keys:
        if not isinstance(data[key], list):
            return False

    # Check string types
    if not isinstance(data["summary"], str):
        return False

    if not isinstance(data["risk_level"], str):
        return False

    if data["risk_level"].upper() not in ["LOW", "MEDIUM", "HIGH"]:
        return False

    return True


def analyze_supply_chain_text(text: str) -> dict:
    """Sends normalized text to local Ollama and enforces the complete full-version schema."""

    # Pre-flight check
    status_ok, err_msg = check_ollama_status()
    if not status_ok:
        return {
            "summary": f"Error: {err_msg}",
            "risk_level": "HIGH",
            "_validation_failed": True,
        }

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

    # Try up to 2 times (initial attempt + 1 retry)
    for attempt in range(2):
        try:
            response = requests.post(OLLAMA_API_URL, json=payload, timeout=90)
            if response.status_code == 200:
                response_json = response.json()
                raw_response = response_json.get("response", "").strip()
                try:
                    data = json.loads(raw_response)
                    if validate_analysis_schema(data):
                        return data
                except (json.JSONDecodeError, TypeError, ValueError):
                    pass
        except Exception:
            pass

    # If we exited the loop without returning valid data
    return {
        "summary": "Error: Model returned an unexpected format. Try re-uploading or check the Ollama model.",
        "risk_level": "HIGH",
        "_validation_failed": True,
    }
