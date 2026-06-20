from app.run import app as fastapi_app

app = fastapi_app

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", reload=True)
