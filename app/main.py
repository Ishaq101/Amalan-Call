"""
Main FastAPI Application for Amal Muslim Reminder Bot
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from app.config.settings import settings
from app.services.database import create_tables, init_db
from app.api.routes import router
from app.scheduler import get_scheduler


def create_app() -> FastAPI:
    """Create and configure the FastAPI application"""
    
    app = FastAPI(
        title=settings.APP_NAME,
        description="Islamic reminder bot with Telegram integration and ICS calendar",
        version="1.0.0"
    )
    
    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Configure appropriately for production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include API router
    app.include_router(router, prefix=settings.API_V1_PREFIX)
    
    # Startup event
    @app.on_event("startup")
    async def startup_event():
        """Initialize database and start scheduler on startup"""
        print("🚀 Starting up...")
        
        # Initialize database tables
        try:
            create_tables()
            print("✅ Database initialized")
        except Exception as e:
            print(f"⚠️ Database initialization skipped: {e}")
        
        # Start scheduler
        try:
            scheduler = get_scheduler()
            scheduler.start()
            print("✅ Scheduler started")
        except Exception as e:
            print(f"⚠️ Scheduler not started: {e}")
    
    # Shutdown event
    @app.on_event("shutdown")
    async def shutdown_event():
        """Cleanup on shutdown"""
        print("🛑 Shutting down...")
        
        # Stop scheduler
        try:
            scheduler = get_scheduler()
            scheduler.stop()
        except Exception as e:
            print(f"Error stopping scheduler: {e}")
    
    # Root endpoint
    @app.get("/")
    async def root():
        return {
            "name": settings.APP_NAME,
            "version": "1.0.0",
            "status": "running"
        }
    
    return app


# Create application instance
app = create_app()


if __name__ == "__main__":
    # Run with uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
