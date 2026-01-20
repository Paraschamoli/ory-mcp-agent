from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="ORY MCP Agent", version="1.0.0")

# Allow frontend to communicate with our API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "ORY MCP Agent is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}