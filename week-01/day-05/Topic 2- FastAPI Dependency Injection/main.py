from fastapi import Depends, FastAPI

app = FastAPI()


def get_current_role():
    return "student"


@app.get("/student/dashboard")
async def student_dashboard(
    role: str = Depends(get_current_role)
):
    return {
        "role": role,
        "message": "Student dashboard"
    }


@app.get("/student/results")
async def student_results(
    role: str = Depends(get_current_role)
):
    return {
        "role": role,
        "message": "Student results"
    }