"""Gunicorn entrypoint for the book-fold Flask application."""

from app import create_app

app = create_app()
