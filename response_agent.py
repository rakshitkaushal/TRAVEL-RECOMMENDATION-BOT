# response_agent.py
from transformers import pipeline
from config import HF_MODEL_NAME

class ResponseAgent:
    def __init__(self):
        self.generator = pipeline("text2text-generation", model=HF_MODEL_NAME)

    def generate_response(self, context):
        """Use model to generate natural response"""
        try:
            prompt = f"Based on this context, should the user visit the place or not? Give a friendly travel advice:\n{context}"
            res = self.generator(prompt, max_new_tokens=100)
            return res[0]["generated_text"]
        except Exception:
            return "Based on the conditions, I'd say it's okay to go — but check the weather closer to your date!"
