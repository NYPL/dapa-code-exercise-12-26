from fastapi import FastAPI
import requests


app = FastAPI()

@app.get("/manifests/{uuid}")
def get_manifest(uuid: str) -> dict:
    response = requests.get(f"https://api-collections.nypl.org/manifests/{uuid}")
    response.raise_for_status()
    return {
        "manifest": response.json(),
    }
