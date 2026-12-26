# Task 1 - SDK Calls, Streaming and Cost

## Technologies
- Python
- FastAPI
- OpenAI SDK
- Anthropic SDK
- Tiktoken
- Server-Sent Events

## Features
1. OpenAI SDK integration
2. Claude SDK integration
3. Streaming responses
4. Token counting
5. Token limit validation
6. API cost calculation
7. API usage logging
8. Daily usage endpoint

## Run Project

pip install -r requirements.txt

uvicorn app.main:app --reload

## Swagger

http://127.0.0.1:8000/docs

## Usage

http://127.0.0.1:8000/usage