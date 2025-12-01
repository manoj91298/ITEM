from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.utils import get_openapi
import os
from datetime import datetime
import logging

from database import init_db, get_db
from routes import (
    companies_router,
    employees_router,
    assets_router,
    assignments_router,
    maintenance_router,
    auth_router,
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Sterna Asset Management System",
    description="Comprehensive asset and company management platform",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============= INCLUDE ROUTERS =============
app.include_router(companies_router)
app.include_router(employees_router)
app.include_router(assets_router)
app.include_router(assignments_router)
app.include_router(maintenance_router)
app.include_router(auth_router)

# ============= CUSTOM OPENAPI =============
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="Sterna Asset Management",
        version="1.0.0",
        description="Complete asset management system for companies",
        routes=app.routes,
    )
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

# ============= HEALTH CHECK ENDPOINT =============
@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "service": "Sterna Asset Management"
    }

# ============= ROOT ENDPOINT =============
@app.get("/", response_class=HTMLResponse)
def homepage():
    """Serve home page"""
    try:
        with open("index.html", "r") as f:
            return f.read()
    except FileNotFoundError:
        return """
        <html>
        <head><title>Sterna Asset Management</title></head>
        <body>
            <h1>Welcome to Sterna Asset Management System</h1>
            <p>API Documentation: <a href="/docs">/docs</a></p>
        </body>
        </html>
        """

# ============= ERROR HANDLERS =============
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code,
            "timestamp": datetime.utcnow().isoformat()
        },
    )

# ============= STARTUP EVENT =============
@app.on_event("startup")
async def startup():
    """Initialize database on startup"""
    logger.info("Starting Sterna Asset Management System...")
    try:
        init_db()
        logger.info("✅ Application started successfully")
    except Exception as e:
        logger.error(f"❌ Startup error: {str(e)}")
        raise

@app.on_event("shutdown")
async def shutdown():
    """Cleanup on shutdown"""
    logger.info("🛑 Application shutting down...")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
