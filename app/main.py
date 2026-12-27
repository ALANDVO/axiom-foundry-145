"""axiom-foundry-145 — Minimal FastAPI service for Wan2.2-inspired video generation."""

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import platform
import sys

app = FastAPI(
    title="axiom-foundry-145",
    description="Wan: Open and Advanced Large-Scale Video Generative Models",
    version="0.1.0",
)


@app.get("/healthz", include_in_schema=False)
async def healthz():
    """Health check endpoint."""
    return {"status": "healthy", "service": "axiom-foundry-145"}


@app.get("/diagnose")
async def diagnose():
    """Diagnose installed packages and environment."""
    packages = {}
    import importlib
    for mod_name in ["torch", "transformers", "diffusers", "accelerate", "PIL", "cv2", "fastapi", "uvicorn"]:
        try:
            mod = importlib.import_module(mod_name)
            packages[mod_name] = {"version": mod.__version__, "available": True}
        except Exception as e:
            packages[mod_name] = {"version": None, "available": False, "error": str(e)}

    python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    return {
        "python_version": python_version,
        "platform": platform.platform(),
        "packages": packages,
    }


@app.get("/")
async def root():
    """Root endpoint with basic info."""
    return {
        "name": "axiom-foundry-145",
        "description": "Wan: Open and Advanced Large-Scale Video Generative Models",
        "version": "0.1.0",
        "docs": "/docs",
    }
