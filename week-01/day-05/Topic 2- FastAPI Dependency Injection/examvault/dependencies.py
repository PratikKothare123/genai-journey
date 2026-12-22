from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from services import AIService

security = HTTPBearer(auto_error=False)

# Mock user store keyed by a simple Bearer token
MOCK_USERS = {
    "student-token-123": {"username": "pratik", "role": "student"},
    "teacher-token-456": {"username": "prof_sharma", "role": "teacher"},
}


def get_ai_service() -> AIService:
    return AIService(model_name="gemini-mock")


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
) -> dict:
    if not credentials or credentials.scheme.lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid Authorization header. Use: Bearer <token>",
        )

    token = credentials.credentials.strip()
    user = MOCK_USERS.get(token)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )

    return user


def require_student(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user["role"] != "student":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: students only",
        )
    return current_user