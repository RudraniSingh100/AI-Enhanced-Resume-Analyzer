"""Portable WSGI entry point for Gunicorn, Vercel, and other Python hosts."""

from app import create_app

app = create_app()
