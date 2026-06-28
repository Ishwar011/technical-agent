from fastapi import FastAPI

from schemas.input import TechnicalRequest

from tools.explain_error import explain_error
from tools.generate_code import generate_code
from tools.generate_sql import generate_sql
from tools.read_schema import read_schema
from logger import logger
from fastapi import Request
import time

from agent import run_agent

app = FastAPI()

@app.middleware("http")
async def log_requests(
    request: Request,
    call_next
):

    start_time = time.time()

    logger.info(
        f"method={request.method} "
        f"path={request.url.path}"
    )

    response = await call_next(
        request
    )

    duration = round(
        time.time() - start_time,
        2
    )

    logger.info(
        f"status={response.status_code} "
        f"duration={duration}s "
        f"path={request.url.path}"
    )

    return response


@app.get("/")
def home():
    return {
        "status": "running"
    }


@app.post("/explain-error")
async def explain_error_api(request: TechnicalRequest):

    result = await explain_error(
        request.query
    )

    return result


@app.post("/generate-code")
async def generate_code_api(
    request: TechnicalRequest
):

    result = await generate_code(
        request.query,
        request.language
    )

    return result


@app.post("/generate-sql")
async def generate_sql_api(request: TechnicalRequest):

    schema = {
        "KPI": [
            "id",
            "title",
            "progressPercent",
            "healthStatus"
        ]
    }

    result = await generate_sql(
        request.query,
        schema
    )

    return result


@app.post("/read-schema")
async def read_schema_api():

    result = read_schema(
        "sample.prisma"
    )

    return result


# @app.post("/agent")
# async def agent_api(request: TechnicalRequest):

#     result = await run_agent(
#         request.query
#     )

#     return result

@app.post("/agent")
async def agent_api(request: TechnicalRequest):

    logger.info(
        f"api_request endpoint=/agent query='{request.query}'"
    )

    result = await run_agent(
        request.query,
        request.code
    )

    logger.info(
        "api_response endpoint=/agent status=200"
    )

    return result