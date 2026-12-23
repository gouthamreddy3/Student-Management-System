import time
import logging

from fastapi import Request

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("student_management")


async def register_middleware(request: Request, call_next):
    start_time = time.time()

    response = await call_next(request)

    process_time = time.time() - start_time

    logger.info(
        "%s %s - %s - %.4f seconds",
        request.method,
        request.url.path,
        response.status_code,
        process_time
    )

    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"

    return response
