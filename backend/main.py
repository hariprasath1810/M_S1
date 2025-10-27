from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import json
import uuid
from graph import graph
from data import generate_synthetic_data

app = FastAPI()

# Add CORS middleware to allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

async def stream_generator(thread_id, prompt):
    """
    A generator function that yields the graph's state as it changes.
    """
    async for chunk in graph.astream(
        {"input": prompt},
        config={"configurable": {"thread_id": thread_id}},
    ):
        yield f"data: {json.dumps(chunk)}\n\n"
        await asyncio.sleep(1)

@app.get("/stream/{prompt}")
async def stream(request: Request, prompt: str):
    """
    A streaming endpoint that returns the graph's state as Server-Sent Events.
    """
    thread_id = str(uuid.uuid4())
    return StreamingResponse(stream_generator(thread_id, prompt), media_type="text/event-stream")

@app.get("/data")
async def get_data():
    """
    An endpoint to retrieve synthetic data for the dashboard.
    """
    return generate_synthetic_data()
