#!/bin/bash
set -e

# EconChain AI - Docker/Linux Entrypoint
# Starts llama-server (llama.cpp) then launches the Streamlit application.
#
# Required environment variables:
#   MODEL_PATH  - Absolute path to the GGUF model file
#   LLAMA_SERVER_URL - (optional) Override the llama-server URL (default: http://127.0.0.1:8080)
#
# Example:
#   MODEL_PATH=/models/meta-llama-3.1-8b.Q4_K_M.gguf ./entrypoint.sh

MODEL_PATH="${MODEL_PATH:-/models/model.gguf}"
LLAMA_PORT="${LLAMA_PORT:-8080}"

# 1. Determine which backend server is available and launch it
BACKEND_PID=""
if command -v ollama >/dev/null 2>&1; then
    echo "Starting Ollama service on port ${LLAMA_PORT}..."
    export OLLAMA_HOST="127.0.0.1:${LLAMA_PORT}"
    ollama serve &
    BACKEND_PID=$!
else
    if [ ! -f "$MODEL_PATH" ]; then
        echo "ERROR: Model GGUF file not found at $MODEL_PATH"
        echo "Set the MODEL_PATH environment variable to the path of your GGUF model."
        exit 1
    fi
    echo "Starting llama-server on port ${LLAMA_PORT} with GGUF: $MODEL_PATH"
    llama-server -m "$MODEL_PATH" --port "$LLAMA_PORT" --host 127.0.0.1 -c 2048 -n 512 --log-disable &
    BACKEND_PID=$!
fi

# 2. Wait for backend to be ready
echo "Waiting for local AI server to initialize..."
MAX_WAIT=60
ELAPSED=0
READY=false

while [ $ELAPSED -lt $MAX_WAIT ]; do
    if curl -sf "http://127.0.0.1:${LLAMA_PORT}/health" >/dev/null 2>&1; then
        READY=true
        break
    fi
    if curl -s "http://127.0.0.1:${LLAMA_PORT}/" 2>/dev/null | grep -q "Ollama is running"; then
        READY=true
        break
    fi
    sleep 2
    ELAPSED=$((ELAPSED + 2))
done

if [ "$READY" = false ]; then
    echo "ERROR: Local AI server did not start within ${MAX_WAIT}s"
    if [ -n "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null
    fi
    exit 1
fi
echo "Local AI server is ready!"

# 3. Launch Streamlit
echo "Starting Streamlit application..."
exec streamlit run app.py --server.port=8501 --server.address=0.0.0.0 --server.headless=true

