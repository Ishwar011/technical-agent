import asyncio

from tools.generate_sql import generate_sql

schema = {
    "KPI": [
        "id",
        "title",
        "progressPercent",
        "healthStatus"
    ]
}

result = asyncio.run(
    generate_sql(
        "Find all critical KPIs below 50 percent progress",
        schema
    )
)

print(result)