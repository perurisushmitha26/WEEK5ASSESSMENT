from google import genai


class GeminiLLM:

    def __init__(self, api_key, model):

        if not api_key:
            raise RuntimeError("Gemini API key is missing")

        self.client = genai.Client(api_key=api_key)
        self.model = model

    async def generate_reply(self, message):

        response = await self.client.aio.models.generate_content(
            model=self.model,
            contents=message
        )

        if not response.text:
            raise RuntimeError("Empty Gemini response")

        return response.text
