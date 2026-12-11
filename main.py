from fastapi import FastAPI

from app.routes.healthy import router as healthy_router
from config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="learning management system backend",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(healthy_router, prefix=settings.API_PREFIX)


@app.get(f"{settings.API_PREFIX}/")
@app.get("/")
def root():
    return {
        "message": f"welcome to {settings.APP_NAME}",
        "version": settings.APP_VERSION,
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.APP_ENV == "development",
    )
