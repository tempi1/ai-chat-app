from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def health_check():
    return {"status": "ok"}

@app.post("/chat")
def chat(request: dict):
    return {
"response": f"Received your message: {request['message']}"
    }