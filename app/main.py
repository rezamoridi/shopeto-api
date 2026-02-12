import time

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.log_config import logging_setup
from api.routes import products
from core.config import settings

from loguru import logger
from starlette.requests import Request



logging_setup()




app = FastAPI(
    title="Shopeto",
    root_path="/api",
)




@app.middleware("http")
async def request_timing_middleware(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    process_time = time.perf_counter() - start_time

    logger.info(
        "HTTP {method} {path} completed in {duration:.4f}s",
        method=request.method,
        path=request.url.path,
        duration=process_time,
    )

    response.headers["X-Process-Time"] = f"{process_time:.6f}"

    return response




app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router=products.router, tags=["Products"])







if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app,
        host=settings.HOST,
        port=int(settings.PORT),
        reload=settings.DEV == "1",
        log_config=None,  # critical
    )
