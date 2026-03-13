from fastapi import FastAPI

app = FastAPI()

tasks = [
    {"task_name": "Update the Assignee on the Task", "project_id": 1, "due_date": "2026-03-14"},
    {"task_name": "Build another API", "project_id": 2, "due_date": "2026-03-16"}
]

@app.get("/tasks")
def get_tasks():
    return tasks

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)