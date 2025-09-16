
Jeripherals.router)
app.include_router(codegen.router)
app.include_router(blockchain.router)

@app.get("/")
async def root():
    return {"status": "AETHER AI backend live"}
```
