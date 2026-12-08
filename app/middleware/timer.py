import time
from fastapi import Request


async def timing_middleware(request: Request, call_next): # call next means it calls the next piece of middleware
    start = time.perf_counter() # high resoluiton timer to calculate the elapsed time
    response = await call_next(request)
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start:.4f}s" # setting up the custom header 
    return response
