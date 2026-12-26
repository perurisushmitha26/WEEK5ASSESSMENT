
import asyncio
import random
import time

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception
)

from google.genai import errors, types

from app.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    MAX_TOOL_ROUNDS
)

from app.tools import TOOL_REGISTRY

from google import genai


client = genai.Client(api_key=GEMINI_API_KEY)


def should_retry(exc):
    if isinstance(exc, errors.ServerError):
        return True

    if isinstance(exc, errors.ClientError):
        return getattr(exc, "code", None) in (429, 500, 502, 503, 504)

    return False


@retry(
    retry=retry_if_exception(should_retry),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    stop=stop_after_attempt(3),
    reraise=True
)
def generate_response(contents):
    return client.models.generate_content(
        model=GEMINI_MODEL,
        contents=contents
    )


def execute_tool(name, arguments):
    if name not in TOOL_REGISTRY:
        return {"error": f"Unknown tool: {name}"}

    try:
        return TOOL_REGISTRY[name](**arguments)
    except Exception as exc:
        return {"error": str(exc)}


async def run_tool_loop(user_message):

    history = [
        types.Content(
            role="user",
            parts=[types.Part(text=user_message)]
        )
    ]

    tool_declarations = []

    for name, func in TOOL_REGISTRY.items():
        tool_declarations.append(
            types.FunctionDeclaration(
                name=name,
                description=func.__doc__ or name,
                parameters=types.Schema(
                    type="OBJECT",
                    properties={
                        "order_id": types.Schema(type="STRING"),
                        "customer_id": types.Schema(type="STRING"),
                        "original_amount": types.Schema(type="NUMBER"),
                        "discount_percent": types.Schema(type="NUMBER")
                    }
                )
            )
        )

    tool = types.Tool(function_declarations=tool_declarations)

    config = types.GenerateContentConfig(
        tools=[tool]
    )

    for round_number in range(1, MAX_TOOL_ROUNDS + 1):

        print(f"\nTool round: {round_number}")

        try:
            response = await asyncio.to_thread(
                generate_response,
                history
            )
        except Exception as exc:
            print("Gemini API error:", exc)
            return

        if not response.candidates:
            print("No Gemini response received")
            return

        model_content = response.candidates[0].content
        history.append(model_content)

        function_calls = [
            part.function_call
            for part in model_content.parts
            if part.function_call
        ]

        if not function_calls:
            print("Gemini:", response.text)
            return

        print("Tool calls in one round:", len(function_calls))

        tasks = [
            asyncio.to_thread(
                execute_tool,
                call.name,
                dict(call.args or {})
            )
            for call in function_calls
        ]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        function_responses = []

        for call, result in zip(function_calls, results):

            if isinstance(result, Exception):
                result = {"error": str(result)}

            print(call.name, ":", result)

            function_responses.append(
                types.Part.from_function_response(
                    name=call.name,
                    response={"result": result}
                )
            )

        history.append(
            types.Content(
                role="user",
                parts=function_responses
            )
        )

    print("Maximum tool rounds reached")


async def main():
    await run_tool_loop(
        "Check order ORD1001, get customer CUST101 "
        "and calculate a 10 percent discount on 1000."
    )


if __name__ == "__main__":
    asyncio.run(main())

