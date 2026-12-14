from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from core.pipeline import run_research_pipeline

# Create the FastAPI app
app = FastAPI(
    title="ResearchMind API",
    description="Simple FastAPI server for the Multi-AI Research Agent",
    version="1.0.0",
)


# Request body format (what the user sends)
class ResearchRequest(BaseModel):
    topic: str


# Response body format (what the API returns)
class ResearchResponse(BaseModel):
    topic: str
    search_results: str
    scraped_content: str
    report: str
    feedback: str


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to ResearchMind API!",
        "docs": "Open /docs in your browser to test the API",
    }


# Health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}


# Main research endpoint
@app.post("/research", response_model=ResearchResponse)
def run_research(request: ResearchRequest):
    topic = request.topic.strip()
    if not topic:
        raise HTTPException(status_code=400, detail="Please provide a valid topic.")

    try:
        result = run_research_pipeline(topic)
        return ResearchResponse(
            topic=topic,
            search_results=result["search_results"],
            scraped_content=result["scraped_content"],
            report=result["report"],
            feedback=result["feedback"],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
