from fastapi import FastAPI

app=FastAPI(title="SalonBuild Ledger")

@app.get('/health')
async def health() -> dict[str,str]:
    return {"message": "Api working fine"}
