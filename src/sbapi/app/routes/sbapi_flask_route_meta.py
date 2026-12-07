"""
meta endpoints like healthcheck & dbcheck
dbinfo, index.
"""
from flask import Flask

app = Flask("__name__")

@app.route("/healthcheck")
def healthcheck() -> str:
    """_summary_
    healthcheck endpoint

    Returns:
        str: Healthcheck message
    """
    return "OK"

