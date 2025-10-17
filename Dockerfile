FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

# Install build deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install the uv CLI globally so we can use `uv install` to populate the managed env.
RUN python -m pip install --upgrade pip && pip install uv

# Copy project metadata first (for dependency resolution/caching)
COPY pyproject.toml pyproject.toml

# Install dependencies using uv. This will create a project-managed environment and install deps.
RUN uv sync

# Copy the rest of the app
COPY . .

EXPOSE 8080

# Start the app inside the uv-managed environment
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]