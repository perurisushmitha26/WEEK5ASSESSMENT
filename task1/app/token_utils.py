import tiktoken

from app.config import MAX_INPUT_TOKENS


def count_tokens(messages):

    encoding = tiktoken.get_encoding("cl100k_base")

    total_tokens = 0

    for message in messages:

        content = message.get("content", "")

        total_tokens += 4

        if isinstance(content, str):
            total_tokens += len(
                encoding.encode(content)
            )
        else:
            total_tokens += len(
                encoding.encode(str(content))
            )

    return total_tokens + 2


def validate_tokens(messages):

    total = count_tokens(messages)

    if total > MAX_INPUT_TOKENS:
        raise ValueError(
            f"Token limit exceeded. "
            f"Maximum: {MAX_INPUT_TOKENS}, "
            f"Received: {total}"
        )

    return total
