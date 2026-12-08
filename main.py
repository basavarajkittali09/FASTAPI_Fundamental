from fastapi import FastAPI
from app.middleware.timer import timing_middleware
from fastapi.middleware.cors import CORSMiddleware
from app.routes.issues import router as issues_router

app = FastAPI()

app.middleware("http")(timing_middleware) # to see the output go to swagger and in reponse headers check for x-process-time

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allowing all domains to access this api, to allow specific domains we can add it to the list by removing the "*" from the list
    allow_credentials=True,
    allow_methods=["*"],  # allowing all domains to access this api
    allow_headers=["*"],  # allowing all domains to access this api
)

app.include_router( issues_router )