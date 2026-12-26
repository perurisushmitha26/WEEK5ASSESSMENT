WEEK 5 ASSESSMENT – GEN AI / ML

Overview

This repository contains the Week 5 Assessment covering four major areas of Generative AI and Machine Learning development. The assessment focuses on LLM SDK integration, reliability, tool calling, conversation memory, and secure backend development.

Task 1 – LLM SDK Usage and Streaming

- Integrated OpenAI and Anthropic SDKs.
- Loaded API credentials using environment variables.
- Implemented LLM prompt and response handling.
- Implemented streaming responses using Server-Sent Events (SSE).
- Compared streaming and non-streaming response times.
- Measured time to first token.
- Implemented token counting using Tiktoken.
- Added token usage and API cost tracking.
- Implemented API request logging.
- Created usage reporting functionality.

Task 2 – Reliability: Retries and Async

- Implemented retry mechanisms using Tenacity.
- Configured exponential backoff and jitter.
- Handled HTTP 429 and 5xx errors.
- Prevented retries for HTTP 401 errors.
- Implemented asynchronous LLM requests using AsyncOpenAI.
- Compared sequential and concurrent execution.
- Used asyncio.gather for parallel execution.
- Controlled concurrency using asyncio.Semaphore.
- Added retry logging and partial failure handling.

Task 3 – Tools and Conversation Memory

- Implemented function calling with three tools:
  - get_order_status
  - get_customer
  - calculate_discount
- Defined tool schemas and descriptions.
- Implemented reusable tool execution loops.
- Supported parallel execution of independent tool calls.
- Added tool error handling and validation.
- Implemented conversation history management.
- Developed sliding-window summarization.
- Maintained token budgets and important conversation facts.

Task 4 – Secured FastAPI Backend with Tests

- Developed asynchronous REST APIs using FastAPI.
- Implemented session creation and chat management.
- Created message retrieval endpoints.
- Used Pydantic for request validation.
- Implemented dependency injection using Depends().
- Added API key authentication.
- Implemented secure secret comparison.
- Added public health check endpoint.
- Implemented consistent HTTP exception handling.
- Configured CORS middleware.
- Developed automated tests using Pytest and TestClient.
- Used dependency overrides and mocked LLM responses.
- Targeted 80% test coverage.

Technologies and Tools

- Python
- FastAPI
- OpenAI SDK
- Anthropic SDK
- PostgreSQL
- SQLAlchemy
- Pydantic
- Tenacity
- Asyncio
- Tiktoken
- Pytest
- Uvicorn
- Git
- GitHub

Key Learning Outcomes

- Working with Large Language Models and official SDKs.
- Implementing real-time LLM streaming.
- Managing token usage and API costs.
- Building reliable asynchronous applications.
- Implementing function calling and tool execution.
- Managing conversation memory and context.
- Developing secure and scalable REST APIs.
- Writing automated backend tests.

Author

Sushmitha Peruri

Repository

Week 5 Assessment – Gen AI / ML
