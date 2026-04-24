from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def الصفحة_الرئيسية():
    return {"status": "المرحلة 1 واجدة 🔥"}
