"""Single-question web demo for the existing support workflow."""

import logging
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from google.adk.runners import InMemoryRunner
from google.genai import types
from pydantic import BaseModel, ConfigDict, Field

from app.agent import app as support_workflow

app = FastAPI(title="Shipping Support")
logger = logging.getLogger(__name__)


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    message: str = Field(min_length=1, max_length=2000)


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return Path(__file__).with_name("vercel_chat.html").read_text(encoding="utf-8")


@app.post("/api/chat")
async def chat(request: ChatRequest) -> dict[str, str]:
    if not os.getenv("GEMINI_API_KEY"):
        raise HTTPException(503, "Configure GEMINI_API_KEY for this deployment.")

    runner = InMemoryRunner(app=support_workflow)
    answer = ""
    try:
        session = await runner.session_service.create_session(
            app_name=support_workflow.name, user_id="visitor"
        )
        message = types.Content(role="user", parts=[types.Part(text=request.message)])
        async for event in runner.run_async(
            user_id="visitor", session_id=session.id, new_message=message
        ):
            if event.error_code:
                raise RuntimeError(f"Agent returned {event.error_code}")
            if event.content and event.content.parts:
                text = "".join(part.text or "" for part in event.content.parts)
                if text and event.author != "classifier_agent":
                    answer = text
    except Exception:
        logger.warning("Shipping agent request failed")
        raise HTTPException(502, "The support agent could not answer. Try again.") from None
    finally:
        await runner.close()

    if not answer:
        raise HTTPException(502, "The support agent returned no answer. Try again.")
    return {"answer": answer}
