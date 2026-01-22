import requests
from app.extensions import config

class LLMClient:
    def __init__(self):
        self.base_url = config.LLM_DOMAIN.rstrip("/")
        self.model = config.LLM_MODEL_NAME

    def chat(self, system_prompt, user_prompt,
             temperature=0.7, top_p=0.9, repetition_penalty=1.1):

        url = f"{self.base_url}/v1/chat/completions"

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": temperature,
            "top_p": top_p,
            "repetition_penalty": repetition_penalty
        }

        resp = requests.post(url, json=payload, timeout=120)
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]
