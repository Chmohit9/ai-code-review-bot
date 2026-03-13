import requests
import json

from config.settings import AI_API_KEY, AI_API_URL, AI_MODEL


headers = {
    "Authorization": f"Bearer {AI_API_KEY}",
    "Content-Type": "application/json"
}


def build_prompt(filename, code):

    prompt = f"""
You are an expert senior software engineer performing a code review.

Review the following file.

File: {filename}

Code:
{code}

Tasks:
1. Detect potential bugs
2. Suggest performance optimizations
3. Recommend better algorithms if applicable
4. Suggest readability improvements
5. Identify missing edge cases

Return structured output in JSON with keys:
bugs
optimizations
readability
algorithm_suggestions
"""

    return prompt


def call_ai_model(prompt):

    payload = {
        "model": AI_MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2
    }

    response = requests.post(
        AI_API_URL,
        headers=headers,
        json=payload
    )

    if response.status_code != 200:
        return {
            "bugs": [],
            "optimizations": [],
            "readability": [],
            "algorithm_suggestions": []
        }

    result = response.json()

    try:
        content = result["choices"][0]["message"]["content"]

        return json.loads(content)

    except Exception:
        return {
            "bugs": [],
            "optimizations": [],
            "readability": [],
            "algorithm_suggestions": []
        }


def review_code_with_ai(filename, code):

    prompt = build_prompt(filename, code)

    ai_result = call_ai_model(prompt)

    return {
        "file": filename,
        "bugs": ai_result.get("bugs", []),
        "optimizations": ai_result.get("optimizations", []),
        "readability": ai_result.get("readability", []),
        "algorithm_suggestions": ai_result.get("algorithm_suggestions", [])
    }