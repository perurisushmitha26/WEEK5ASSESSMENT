from app.config import (
    OPENAI_INPUT_COST,
    OPENAI_OUTPUT_COST,
    CLAUDE_INPUT_COST,
    CLAUDE_OUTPUT_COST
)


def calculate_cost(provider, input_tokens, output_tokens):

    if provider == "openai":

        input_rate = OPENAI_INPUT_COST
        output_rate = OPENAI_OUTPUT_COST

    else:

        input_rate = CLAUDE_INPUT_COST
        output_rate = CLAUDE_OUTPUT_COST

    input_cost = (
        input_tokens * input_rate / 1_000_000
    )

    output_cost = (
        output_tokens * output_rate / 1_000_000
    )

    return round(input_cost + output_cost, 8)
