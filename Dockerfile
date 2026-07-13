# Build the final application image
FROM python:3.11-slim

# Set system environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV OLLAMA_HOST=http://localhost:11434

# Set the working folder inside the container image
WORKDIR /app

# Install local system dependencies for Tesseract OCR, curl, and procps (process management)
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    curl \
    procps \
    && rm -rf /var/lib/apt/lists/*

# Download and install the standalone Ollama Linux binary directly.
# This avoids pulling the massive ollama/ollama:latest image (3.11 GB),
# reducing build time, network bandwidth, and runner disk space pressure.
RUN curl -L https://ollama.com/download/ollama-linux-amd64 -o /usr/bin/ollama && \
    chmod +x /usr/bin/ollama

# Copy and install Python requirement modules
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

# Copy the remaining project application files over
COPY . .

# Set up logging dir
RUN mkdir -p /var/log

# Pre-pull the qwen2.5:3b model during docker build
# We spin up a temporary Ollama daemon in the background, run pull, and terminate it
RUN (ollama serve > /var/log/ollama_build.log 2>&1 &) && \
    sleep 5 && \
    ollama pull qwen2.5:3b && \
    pkill -f ollama

# Expose the standard interface port for Streamlit
EXPOSE 8501

# Make entrypoint executable
RUN chmod +x entrypoint.sh

# Boot command using our entrypoint script
CMD ["/app/entrypoint.sh"]