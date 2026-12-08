from app.settings import settings

if __name__ == "__main__":
    import uvicorn

    reload = False
    if settings.app.env == "dev":
        reload = True
    uvicorn.run(app="app.core.setup:app", host="0.0.0.0", port=settings.app.port, reload=reload)
