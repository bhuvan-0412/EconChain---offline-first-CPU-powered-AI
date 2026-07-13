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

if [ ! -f "$MODEL_PATH" ]; then
    echo "ERROR: Model file not found at $MODEL_PATH"
    echo "Set the MODEL_PATH environment variable to the path of your GGUF model."
    exit 1
fi

# Start llama-server in the background
echo "Starting llama-server with model: $MODEL_PATH"
llama-server -m "$MODEL_PATH" --port "$LLAMA_PORT" --host 127.0.0.1 -c 2048 -n 512 --log-disable &
LLAMA_PID=$!

# Wait for llama-server to be ready (health check)
echo "Waiting for llama-server to be ready..."
MAX_WAIT=60
ELAPSED=0
until curl -sf "http://127.0.0.1:${LLAMA_PORT}/health" > /dev/null 2>&1; do
    if [ $ELAPSED -ge $MAX_WAIT ]; then
        echo "ERROR: llama-server did not start within ${MAX_WAIT}s"
        kill $LLAMA_PID 2>/dev/null
        exit 1
    fi
    sleep 2
    ELAPSED=$((ELAPSED + 2))
done
echo "llama-server is ready!"

# Start Streamlit in the foreground
echo "Starting Streamlit application..."
exec streamlit run app.py --server.port=8501 --server.address=0.0.0.0 --server.headless=true
