from fastapi import FastAPI, Depends

app = FastAPI()


class FakeDatabase:
    def get_users(self):
        return ["Pratik", "Rahul", "Amit"]

    def get_questions(self):
        return ["Explain RAG", "What are embeddings?"]


def get_database():
    db = FakeDatabase()
    try:
        yield db
    finally:
        print("Database dependency cleanup")


@app.get("/users")
async def get_users(db: FakeDatabase = Depends(get_database)):
    return {"users": db.get_users()}


@app.get("/questions")
async def get_questions(db: FakeDatabase = Depends(get_database)):
    return {"questions": db.get_questions()}