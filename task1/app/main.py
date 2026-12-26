import json
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app.providers import (
    ask_openai,
    ask_claude,
    stream_openai
)

from app.token_utils import validate_tokens


app = FastAPI(
    title="Task 1 - SDK Calls, Streaming and Cost",
    description="OpenAI and Claude SDK integration",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    prompt: str
    provider: str = "openai"
    system: str = "You are a helpful AI assistant."


@app.get("/")
def home():

    return {
        "message": "Task 1 SDK Streaming API is running"
    }


@app.post("/chat/openai")
def openai_chat(request: ChatRequest):

    try:
        result = ask_openai(request.prompt)
        return result

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/chat/claude")
def claude_chat(request: ChatRequest):

    try:
        result = ask_claude(
            request.prompt,
            request.system
        )

        return result

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/chat/stream")
def chat_stream(request: ChatRequest):

    if request.provider.lower() != "openai":
        raise HTTPException(
            status_code=400,
            detail="Streaming is currently implemented for OpenAI only"
        )

    try:
        validate_tokens([
            {"role": "user", "content": request.prompt}
        ])

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    def generate():

        try:

            for token in stream_openai(request.prompt):

                yield (
                    "data: "
                    + json.dumps({"token": token})
                    + "\n\n"
                )

            yield 'data: {"done": true}\n\n'

        except Exception as e:

            yield (
                "data: "
                + json.dumps({"error": str(e)})
                + "\n\n"
            )

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


@app.get("/usage")
def get_usage():

    log_file = Path("logs/usage.jsonl")

    today = datetime.now().astimezone().date()

    total_tokens = 0
    total_cost = 0.0
    total_requests = 0

    if log_file.exists():

        with open(log_file, "r", encoding="utf-8") as file:

            for line in file:

                try:
                    record = json.loads(line)

                    record_date = datetime.fromisoformat(
                        record["date"]
                    ).date()

                    if record_date == today:

                        total_tokens += record["total_tokens"]
                        total_cost += record["cost"]
                        total_requests += 1

                except (ValueError, KeyError, TypeError):
                    continue

    return {
        "date": str(today),
        "total_requests": total_requests,
        "total_tokens": total_tokens,
        "total_cost": round(total_cost, 8)
    }
