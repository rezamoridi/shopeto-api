FROM python:3.12-slim

# Prevent Python from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE=1
# Ensure stdout/stderr are unbuffered
ENV PYTHONUNBUFFERED=1

WORKDIR /shopeto

# System deps (only if needed — keep minimal)
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc \
    && rm -rf /var/lib/apt/lists/*

# Install dependencies first (better layer caching)
COPY requirements.txt .
RUN pip install \
  -i https://mirror-pypi.runflare.com/simple \
  --extra-index-url https://pypi.org/simple \
  -r requirements.txt


# Copy project
COPY . .


EXPOSE 8000

CMD ["fastapi", "dev", "./app/main.py"]
