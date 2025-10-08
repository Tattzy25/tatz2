#!/usr/bin/env python3
"""
Life Ink API - Development Server
Run this script to start the FastAPI development server
"""
import uvicorn
from app.config import settings

if __name__ == "__main__":
    print(f"""
╔════════════════════════════════════════════════════════════╗
║  {settings.APP_NAME} v{settings.APP_VERSION}                     ║
║  AI-Powered Tattoo Design Generator                        ║
╚════════════════════════════════════════════════════════════╝

Starting server...
🚀 API: http://localhost:8000
📚 Docs: http://localhost:8000/docs
📖 ReDoc: http://localhost:8000/redoc

Press CTRL+C to stop the server
""")
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )
