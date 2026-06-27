"""
Vercel serverless entrypoint.

Vercel's Python runtime looks for an `app` (ASGI/WSGI) object in
api/index.py. This file just imports the real FastAPI app defined in
app/main.py so we don't have to duplicate any code.
"""

import sys
import os

# Make sure the project root is importable so "from app.main import app" works
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.main import app  # noqa: E402  (the FastAPI app Vercel will serve)
