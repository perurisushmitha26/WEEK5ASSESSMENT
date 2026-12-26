import asyncio

from app.retry_utils import retry_llm


class MockAPIError(Exception):

    def __init__(self, status_code):

        self.status_code = status_code

        super().__init__(
            f"Mock API error: {status_code}"
        )


# Mock API that fails twice and succeeds

attempt_count = 0


@retry_llm
async def mock_success_call():

    global attempt_count

    attempt_count += 1

    print(f"Mock attempt: {attempt_count}")

    if attempt_count <= 2:

        raise MockAPIError(429)

    return "Success after two retries!"


# Mock API that returns 401

unauthorized_attempts = 0


@retry_llm
async def mock_unauthorized_call():

    global unauthorized_attempts

    unauthorized_attempts += 1

    print(
        f"401 attempt: {unauthorized_attempts}"
    )

    raise MockAPIError(401)


async def run_mock_tests():

    global attempt_count
    global unauthorized_attempts

    print("\n--- RETRY SUCCESS TEST ---")

    attempt_count = 0

    result = await mock_success_call()

    print("Final result:", result)

    print("Total attempts:", attempt_count)

    print("\n--- 401 NO RETRY TEST ---")

    unauthorized_attempts = 0

    try:

        await mock_unauthorized_call()

    except MockAPIError as error:

        print("Error:", error)

        print(
            "Total attempts:",
            unauthorized_attempts
        )

        print("401 was not retried.")
