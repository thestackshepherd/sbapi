FROM python:3.15-slim

RUN mkdir -p /app

WORKDIR /app

COPY .python-version pyproject.toml uv.lock ./
# uv gets its own venv so pip never installs into the system Python.
RUN python -m venv /opt/uv \
    && /opt/uv/bin/pip install --no-cache-dir 'uv>=0.12.3,<0.13' \
    && ln -s /opt/uv/bin/uv /usr/local/bin/uv
RUN uv sync --frozen --no-dev --no-install-project

COPY README.md ./
COPY src ./src
RUN uv sync --frozen --no-dev

EXPOSE 8080

CMD ["uv", "run", "--no-sync", "gunicorn", "--bind", "0.0.0.0:8080", "sbapi.rest.wsgi:app"]
