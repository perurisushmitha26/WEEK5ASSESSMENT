import asyncio

from app.mock_test import run_mock_tests

from app.async_runner import run_async_comparison


async def main():

    print("=" * 50)

    print("TASK 2 - RELIABILITY: RETRIES AND ASYNC")

    print("=" * 50)

    # Test retry behavior

    await run_mock_tests()

    # Test sequential and parallel execution

    await run_async_comparison()

    print("\nTASK 2 COMPLETED SUCCESSFULLY")


if __name__ == "__main__":

    asyncio.run(main())
