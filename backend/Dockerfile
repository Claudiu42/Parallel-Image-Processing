FROM python:3.11-slim

WORKDIR /app

# Install system dependencies (useful for image processing libraries if needed later)
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create uploads directory
RUN mkdir -p /app/uploads

# Expose the API port
EXPOSE 8000
