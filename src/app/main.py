from fastapi import FastAPI
from src.config.settings import settings
from src.api import campaigns, creative_assets, conversion_events, attribution_windows, anomaly_rules, analysis, reports
from src.db.init_db import init_tables

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    debug=settings.DEBUG,
)

app.include_router(campaigns.router)
app.include_router(creative_assets.router)
app.include_router(conversion_events.router)
app.include_router(attribution_windows.router)
app.include_router(anomaly_rules.router)
app.include_router(analysis.router)
app.include_router(reports.router)


@app.on_event("startup")
def on_startup():
    init_tables()


@app.get("/health")
def health_check():
    return {"status": "ok"}
