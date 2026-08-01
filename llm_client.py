from google import genai
from app.config import GEMINI_API_KEY, MODEL


class LLMClient:

    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def generate_response(self, context: str, question: str):

        prompt = f"""
You are an AI Shopping Assistant.

Answer ONLY using the product catalog below.

If the answer is not available in the catalog,
say "I couldn't find that information."

-----------------------
PRODUCT CATALOG

{context}

-----------------------

User Question:

{question}
"""
        print("Using model:", MODEL)
        response = self.client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        return response.text


llm_client = LLMClient()