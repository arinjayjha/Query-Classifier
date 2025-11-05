import os, json
from typing import Dict, Any
from openai import AzureOpenAI

SYSTEM_PROMPT = """You are a support ticket classifier. Classify the user's query into exactly one of these categories:
- billing
- technical_issue
- login_issue
- account_management
- product_information
- feedback
- other

Respond with strict JSON on one line:
{"label": "<one_of_the_above>", "explanation": "<brief reason>"}"""

def get_client() -> AzureOpenAI:
    return AzureOpenAI(
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        api_version=os.getenv("AZURE_OPENAI_API_VERSION")
    )

def classify_with_genai(query: str) -> Dict[str, Any]:
    client = get_client()
    temperature = float(os.getenv("GENAI_TEMPERATURE", 0))
    max_tokens = int(float(os.getenv("GENAI_MAX_TOKENS", 200)))

    resp = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query}
        ],
        temperature=temperature,
        max_tokens=max_tokens,
        response_format={"type": "json_object"},
    )
    content = resp.choices[0].message.content
    try:
        data = json.loads(content)
        label = str(data.get("label", "other")).strip().lower()
        explanation = str(data.get("explanation", "")).strip()
    except Exception:
        label = "other"
        explanation = "LLM returned unexpected format; defaulted to 'other'."
    return {"label": label, "explanation": explanation, "raw": content}
