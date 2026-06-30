#!/bin/bash
set -e

# Start Ollama in the background
echo "Starting Ollama daemon..."
ollama serve > /var/log/ollama.log 2>&1 &

# Wait for Ollama to be ready
echo "Waiting for Ollama to start..."
until curl -s http://localhost:11434/api/tags > /dev/null; do
    sleep 1
done
echo "Ollama is ready!"

# Show available models
echo "Installed models:"
ollama list

# Start Streamlit application in the foreground
echo "Starting Streamlit application..."
exec streamlit run app.py --server.port=8501 --server.address=0.0.0.0
