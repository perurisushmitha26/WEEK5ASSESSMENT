import asyncio
import time

from openai import AsyncOpenAI

from app.config import (
    OPENAI_API_KEY,
    OPENAI_MODEL
)

from app.retry_utils import retry_llm


client = AsyncOpenAI(
    api_key=OPENAI_API_KEY
)


QUESTIONS = [
    "What is Python?",
    "What is Artificial Intelligence?",
    "Explain machine learning.",
    "What is deep learning?",
    "What is an API?",
    "Explain FastAPI.",
    "What is PostgreSQL?",
    "What is an LLM?",
    "Explain cloud computing.",
    "What is asynchronous programming?"
]


@retry_llm
async def ask_question(question, semaphore):

    async with semaphore:

        response = await client.chat.completions.create(

            model=OPENAI_MODEL,

            messages=[
                {
                    "role": "user",
                    "content": question
                }
            ],

            max_tokens=150
        )

        answer = response.choices[0].message.content

        return answer


# Handle individual failures

async def safe_question(question, semaphore):

    try:

        answer = await ask_question(
            question,
            semaphore
        )

        return {
            "question": question,
            "answer": answer,
            "status": "success"
        }

    except Exception as error:

        return {
            "question": question,
            "answer": None,
            "status": "failed",
            "error": str(error)
        }


# Run 10 questions sequentially

async def run_sequential():

    print("\n--- SEQUENTIAL EXECUTION ---")

    semaphore = asyncio.Semaphore(1)

    start = time.perf_counter()

    results = []

    for question in QUESTIONS:

        result = await safe_question(
            question,
            semaphore
        )

        results.append(result)

        print(
            result["status"],
            "-",
            result["question"]
        )

    elapsed = time.perf_counter() - start

    print("Sequential time:", round(elapsed, 2), "seconds")

    return results, elapsed


# Run 10 questions in parallel

async def run_parallel():

    print("\n--- PARALLEL EXECUTION ---")

    semaphore = asyncio.Semaphore(3)

    start = time.perf_counter()

    results = await asyncio.gather(

        *[
            safe_question(question, semaphore)
            for question in QUESTIONS
        ]

    )

    elapsed = time.perf_counter() - start

    for result in results:

        print(
            result["status"],
            "-",
            result["question"]
        )

    print("Parallel time:", round(elapsed, 2), "seconds")

    return results, elapsed


async def run_async_comparison():

    sequential_results, sequential_time = (
        await run_sequential()
    )

    parallel_results, parallel_time = (
        await run_parallel()
    )

    print("\n--- PERFORMANCE COMPARISON ---")

    print(
        "Sequential:",
        round(sequential_time, 2),
        "seconds"
    )

    print(
        "Parallel:",
        round(parallel_time, 2),
        "seconds"
    )

    print(
        "Sequential successful:",
        sum(
            r["status"] == "success"
            for r in sequential_results
        )
    )

    print(
        "Parallel successful:",
        sum(
            r["status"] == "success"
            for r in parallel_results
        )
    )

    print(
        "Parallel failed:",
        sum(
            r["status"] == "failed"
            for r in parallel_results
        )
    )

    return {
        "sequential_time": sequential_time,
        "parallel_time": parallel_time,
        "sequential_results": sequential_results,
        "parallel_results": parallel_results
    }
