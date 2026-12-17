"""
Web service for model inference.
"""

# pylint: disable=too-few-public-methods, undefined-variable, unused-import, assignment-from-no-return, duplicate-code

from fastapi import FastAPI

from lab_8_analysis.main import LLMPipeline


def init_application() -> tuple[FastAPI, LLMPipeline]:
    """
    Initialize core application.

    Run: uvicorn lab_8_analysis.service:app --reload

    Returns:
        tuple[FastAPI, LLMPipeline]: instance of server and pipeline
    """


app, pipeline = (None, None)
