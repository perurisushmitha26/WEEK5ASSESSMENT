import json
import tiktoken

from google import genai
from google.genai import types

from app.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    SYSTEM_TOKEN_BUDGET,
    HISTORY_TOKEN_BUDGET,
    OUTPUT_TOKEN_BUDGET
)

client = genai.Client(api_key=GEMINI_API_KEY)

encoding = tiktoken.get_encoding("cl100k_base")

SYSTEM_PROMPT = """
You are a helpful assistant.
Remember important facts from previous conversations.
Answer using the available conversation history.
"""


class Conversation:

    def __init__(self):

        self.messages = []
        self.summary = ""
        self.turn_count = 0

    def count_tokens(self, text):

        return len(encoding.encode(text))

    def get_contents(self):

        contents = []

        if self.summary:
            contents.append(
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_text(
                            text="Previous conversation summary: "
                            + self.summary
                        )
                    ]
                )
            )

        for message in self.messages:

            contents.append(
                types.Content(
                    role=message["role"],
                    parts=[
                        types.Part.from_text(
                            text=message["content"]
                        )
                    ]
                )
            )

        return contents

    def summarize_old_messages(self):

        if len(self.messages) <= 4:
            return

        old_messages = self.messages[:-4]

        prompt = f"""
Summarize the following conversation.

Preserve important facts, names, IDs and preferences.
Never forget the project code name BLUEBIRD-2026
if it appears in the conversation.

Previous summary:
{self.summary}

Older conversation:
{json.dumps(old_messages)}

Return a concise summary.
"""

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                max_output_tokens=500
            )
        )

        if response.text:
            self.summary = response.text

        self.messages = self.messages[-4:]

        print("\nOlder conversation summarized.")

    def enforce_history_budget(self):

        while True:

            history_text = json.dumps({
                "summary": self.summary,
                "messages": self.messages
            })

            if self.count_tokens(history_text) <= HISTORY_TOKEN_BUDGET:
                break

            old_count = len(self.messages)

            self.summarize_old_messages()

            if len(self.messages) == old_count:
                raise ValueError(
                    "Unable to reduce conversation history."
                )

    def chat(self, user_message):

        self.turn_count += 1

        print(f"\nTurn: {self.turn_count}")

        self.messages.append({
            "role": "user",
            "content": user_message
        })

        system_tokens = self.count_tokens(SYSTEM_PROMPT)

        if system_tokens > SYSTEM_TOKEN_BUDGET:
            raise ValueError("System prompt exceeds budget.")

        self.enforce_history_budget()

        response = client.models.generate_content(

            model=GEMINI_MODEL,

            contents=self.get_contents(),

            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                max_output_tokens=OUTPUT_TOKEN_BUDGET
            )
        )

        answer = response.text or ""

        self.messages.append({
            "role": "model",
            "content": answer
        })

        return answer

    def show_memory(self):

        return {
            "turn_count": self.turn_count,
            "summary": self.summary,
            "messages": self.messages
        }
