import time

from openai import OpenAI
from anthropic import Anthropic

from app.config import (
    OPENAI_API_KEY,
    ANTHROPIC_API_KEY,
    OPENAI_MODEL,
    CLAUDE_MODEL
)

from app.token_utils import validate_tokens
from app.cost import calculate_cost
from app.logger import log_usage


openai_client = OpenAI(
    api_key=OPENAI_API_KEY
)

claude_client = Anthropic(
    api_key=ANTHROPIC_API_KEY
)


# OPENAI NON-STREAMING

def ask_openai(prompt):

    messages = [
        {"role": "user", "content": prompt}
    ]

    input_tokens = validate_tokens(messages)

    start_time = time.perf_counter()

    response = openai_client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=messages
    )

    elapsed = time.perf_counter() - start_time

    answer = response.choices[0].message.content

    usage = response.usage

    input_count = usage.prompt_tokens
    output_count = usage.completion_tokens
    total_count = usage.total_tokens

    cost = calculate_cost(
        "openai",
        input_count,
        output_count
    )

    log_usage(
        "openai",
        OPENAI_MODEL,
        input_count,
        output_count,
        total_count,
        cost,
        elapsed
    )

    print("Provider: OpenAI")
    print("Model:", OPENAI_MODEL)
    print("Answer:", answer)
    print("Input tokens:", input_count)
    print("Output tokens:", output_count)
    print("Total tokens:", total_count)
    print("Cost:", cost)
    print("Response time:", elapsed)

    return {
        "answer": answer,
        "model": OPENAI_MODEL,
        "input_tokens": input_count,
        "output_tokens": output_count,
        "total_tokens": total_count,
        "cost": cost,
        "response_time": elapsed
    }


# CLAUDE NON-STREAMING

def ask_claude(prompt, system):

    messages = [
        {"role": "user", "content": prompt}
    ]

    validate_tokens(messages)

    start_time = time.perf_counter()

    response = claude_client.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=1024,
        system=system,
        messages=messages
    )

    elapsed = time.perf_counter() - start_time

    answer = "".join(
        block.text
        for block in response.content
        if block.type == "text"
    )

    input_count = response.usage.input_tokens
    output_count = response.usage.output_tokens
    total_count = input_count + output_count

    cost = calculate_cost(
        "claude",
        input_count,
        output_count
    )

    log_usage(
        "claude",
        CLAUDE_MODEL,
        input_count,
        output_count,
        total_count,
        cost,
        elapsed
    )

    print("Provider: Claude")
    print("Model:", CLAUDE_MODEL)
    print("Answer:", answer)
    print("Input tokens:", input_count)
    print("Output tokens:", output_count)
    print("Total tokens:", total_count)
    print("Cost:", cost)
    print("Response time:", elapsed)

    return {
        "answer": answer,
        "model": CLAUDE_MODEL,
        "input_tokens": input_count,
        "output_tokens": output_count,
        "total_tokens": total_count,
        "cost": cost,
        "response_time": elapsed
    }


# OPENAI STREAMING

def stream_openai(prompt):

    messages = [
        {"role": "user", "content": prompt}
    ]

    input_tokens = validate_tokens(messages)

    start_time = time.perf_counter()
    first_token_time = None

    stream = openai_client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=messages,
        stream=True,
        stream_options={"include_usage": True}
    )

    answer_parts = []
    usage = None

    for chunk in stream:

        if chunk.usage is not None:
            usage = chunk.usage

        if not chunk.choices:
            continue

        content = chunk.choices[0].delta.content

        if content:

            if first_token_time is None:
                first_token_time = (
                    time.perf_counter() - start_time
                )

            answer_parts.append(content)

            yield content

    elapsed = time.perf_counter() - start_time

    answer = "".join(answer_parts)

    if usage is not None:

        input_count = usage.prompt_tokens
        output_count = usage.completion_tokens

    else:

        import tiktoken

        encoding = tiktoken.get_encoding("cl100k_base")

        input_count = input_tokens
        output_count = len(encoding.encode(answer))

    total_count = input_count + output_count

    cost = calculate_cost(
        "openai",
        input_count,
        output_count
    )

    log_usage(
        "openai",
        OPENAI_MODEL,
        input_count,
        output_count,
        total_count,
        cost,
        elapsed,
        first_token_time
    )

    print("\nStreaming completed")
    print("Time to first token:", first_token_time)
    print("Total response time:", elapsed)
    print("Total tokens:", total_count)
    print("Cost:", cost)
