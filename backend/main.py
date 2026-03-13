from database.db import init_db

init_db()

from fastapi import FastAPI, Request, HTTPException
import uvicorn

from backend.github_service import (
    verify_webhook_signature,
    get_pull_request_files,
    post_review_comment
)

from backend.analysis_engine import run_static_analysis
from backend.ai_engine import review_code_with_ai
from backend.scoring_engine import calculate_quality_score
from backend.report_generator import generate_review_report


app = FastAPI()


@app.get("/")
def root():
    return {"status": "AI Code Review Bot Running"}


@app.post("/webhook")
async def github_webhook(request: Request):

    payload = await request.json()
    headers = request.headers

    # verify webhook
    if not verify_webhook_signature(headers, payload):
        raise HTTPException(status_code=403, detail="Invalid webhook signature")

    event = headers.get("X-GitHub-Event")

    if event != "pull_request":
        return {"message": "Event ignored"}

    action = payload.get("action")
    if action not in ["opened", "synchronize"]:
        return {"message": "Action ignored"}

    repo_name = payload["repository"]["full_name"]
    pr_number = payload["pull_request"]["number"]

    # fetch changed files
    files = get_pull_request_files(repo_name, pr_number)

    all_analysis_results = []
    all_ai_results = []

    for file in files:

        filename = file["filename"]
        patch = file.get("patch", "")

        # run static analysis
        analysis_result = run_static_analysis(filename, patch)

        # run ai review
        ai_result = review_code_with_ai(filename, patch)

        all_analysis_results.append(analysis_result)
        all_ai_results.append(ai_result)

    # calculate score
    score = calculate_quality_score(all_analysis_results, all_ai_results)

    # generate report
    report = generate_review_report(
        repo_name,
        pr_number,
        all_analysis_results,
        all_ai_results,
        score
    )

    # post comment to github
    post_review_comment(repo_name, pr_number, report)

    return {"status": "Review completed"}


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )