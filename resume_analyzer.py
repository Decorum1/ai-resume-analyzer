import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"

resume = input("Paste your resume here:\n\n")

prompt = f"""
You are a professional recruiter.

Analyze this resume and provide:

1. Resume score out of 10
2. Strengths
3. Weaknesses
4. Suggestions for improvement

Resume:

{resume}
"""

data = {
    "model": MODEL,
    "prompt": prompt,
    "stream": False
}

response = requests.post(OLLAMA_URL, json=data)

if response.status_code == 200:
    answer = response.json()["response"]
    print("\nAI ANALYSIS:\n")
    print(answer)
else:
    print("Error:", response.text)
