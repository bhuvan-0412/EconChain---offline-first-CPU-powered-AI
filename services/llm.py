import requests
import json

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"

def analyze_supply_chain_text(text: str) -> dict:
    """Detects if an image contains multiple different news stories or concepts

    and splits them into clean, separate tabs.
    """
    
    prompt = f"""
    You are an expert financial and macroeconomic intelligence agent.
    The text provided comes from a newspaper page with multiple vertical columns. It contains completely separate articles covering different regions (e.g., Indian state budgets, taxi aggregators, and Middle East conflicts).
    
    CRITICAL: You must scan the entire text and create a separate object inside the "detected_stories" list for EVERY single distinct headline or news topic found. Do not group them together, and do not drop any story.

    The expected JSON output schema MUST be exactly:
    {{
      "detected_stories": [
        {{
          "story_title": "Short, clear headline of the specific article found",
          "summary": "Simple, clean summary of what this specific article is about.",
          "root_causes": ["What main reason or action caused this situation?"],
          "profitable_entities": ["Who profits, wins, or gains money/market share here and why"],
          "custom_simulator_metrics": [
            {{
              "metric_name": "Specific risk slider name 1 (e.g. 'Strait Blockade Strain' or 'State Budget Pressure')",
              "baseline_value": 30
            }},
            {{
              "metric_name": "Specific risk slider name 2 for this story",
              "baseline_value": 40
            }},
            {{
              "metric_name": "Specific risk slider name 3 for this story",
              "baseline_value": 20
            }}
          ],
          "companies": ["Companies mentioned in this story"],
          "countries": ["Countries affected by this story"],
          "products": ["Commodities, assets, or products here"],
          "economic_indicators": ["Budget numbers, inflation, or metrics here"],
          "risks": ["Specific dangers or problems logged here"],
          "recommendations": ["Simple financial advice or next steps for this story"],
          "risk_level": "LOW or MEDIUM or HIGH"
        }}
      ]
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
            return json.loads(response.json().get("response", "{}"))
        else:
            return {"detected_stories": [{"story_title": "System Parse Error", "summary": "Ollama gave an error response.", "risk_level": "HIGH"}]}
    except Exception as e:
        return {"detected_stories": [{"story_title": "System Route Failure", "summary": f"Could not connect to Ollama: {str(e)}", "risk_level": "HIGH"}]}