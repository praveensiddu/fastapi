from fastapi import FastAPI
import uvicorn

app1 = FastAPI()

@app1.get("/")
async def read_root() -> dict[str, str]:
    return {"message": "Hello, World!"}

# code starts executing from the main function
if __name__ == "__main__":
    # uvicorn provides the webserver functionality like apache server
    # reload=True tells unicorm to reload the python script if it changes.
    uvicorn.run("fix_03_mywebapp:app", host="127.0.0.1", port=8000, reload=True)