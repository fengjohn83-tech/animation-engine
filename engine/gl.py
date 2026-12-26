"""OpenGL context setup shared by the renderer and environment checks."""

import os

import moderngl


def create_standalone_context(require=330):
    """Create a context, selecting EGL for headless Linux sessions."""
    if not os.environ.get("DISPLAY"):
        return moderngl.create_standalone_context(require=require, backend="egl")
    return moderngl.create_standalone_context(require=require)
