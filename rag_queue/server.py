from fastapi import FastAPI
from .client.rq_client import queue
from .queues.worker import process_query
from fastapi import Query

app = FastAPI()

@app.post("/")
def root():
    return {"status": "API running"}


@app.post("/chat")
async def chat(query: str = "The chat query of user"):
    job = queue.enqueue(process_query, query)
    return {
        "status": "queued",
        "job_id": job.id
    }
@app.get("/job-status")
def get_result(
        job_id: str =Query(..., description="job id")
):
    job =queue.fetch_job(job_id=job_id)
    result =job.result_value()

    return {"result": result}



