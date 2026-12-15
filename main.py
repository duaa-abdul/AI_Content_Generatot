
import os
import markdown

from fastapi import FastAPI, Request, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from dotenv import load_dotenv

from agents.content_agents import create_content_crew

load_dotenv()

app = FastAPI(
    title="AI Content Research and Generation Platform"
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates = Jinja2Templates(directory="templates")


class TopicRequest(BaseModel):
    topic: str = Field(min_length=3, max_length=300)


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/api/generate")
async def generate_content(data: TopicRequest):

    if not os.getenv("GROQ_API_KEY"):
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY is missing."
        )

    try:
        result = create_content_crew(data.topic)

        final_report = str(result)

        return {
            "success": True,
            "topic": data.topic,
            "report": final_report,
            "html_report": markdown.markdown(
                final_report,
                extensions=["extra", "sane_lists"]
            )
        }

    except Exception as error:
        print("Content generation error:", error)

        raise HTTPException(
            status_code=500,
            detail="Content generation failed. Check server logs."
        )


@app.get("/health")
async def health():
    return {"status": "healthy"}
