FROM python:3.15-slim

RUN mkdir -p /app

WORKDIR /app

COPY .python-version pyproject.toml uv.lock ./
# uv gets its own venv so pip never installs into the system Python.
RUN python -m venv /opt/uv \
    && /opt/uv/bin/pip install --no-cache-dir 'uv>=0.12.3,<0.13' \
    && ln -s /opt/uv/bin/uv /usr/local/bin/uv
# --no-build installs wheels only, so no package setup scripts run. sbapi itself
# isn't installed (it has no wheel); Python finds it through PYTHONPATH.
RUN uv sync --frozen --no-dev --no-install-project --no-build

COPY src ./src
ENV PYTHONPATH=/app/src

EXPOSE 8080

CMD ["uv", "run", "--no-sync", "gunicorn", "--bind", "0.0.0.0:8080", "sbapi.rest.wsgi:app"]
