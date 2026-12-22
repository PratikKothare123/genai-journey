from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


def get_current_user(token: str = Depends(oauth2_scheme)):

    # Simplified demonstration only.
    # In production, verify JWT signature, expiry,
    # issuer and audience using a trusted JWT library.

    if token != "valid-demo-token":
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    return {
        "user_id": "123",
        "name": "Pratik",
        "role": "student"
    }


# @app.get("/student/dashboard")
# async def student_dashboard(
#     user: dict = Depends(get_current_user)
# ):
#     return {
#         "message": "Welcome to dashboard",
#         "user": user
#     }
    
def require_student(
    user: dict = Depends(get_current_user)
):
    if user["role"] != "student":
        raise HTTPException(
            status_code=403,
            detail="Student access only"
        )

    return user


@app.get("/student/dashboard")
async def student_dashboard(
    user: dict = Depends(require_student)
):
    return {"message": f"Welcome {user['name']}"}