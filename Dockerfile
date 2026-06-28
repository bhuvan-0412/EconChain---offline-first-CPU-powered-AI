# Use a clean, official python base image
FROM python:3.11-slim

# Set system environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working folder inside the container image
WORKDIR /app

# Install local system dependencies for Tesseract OCR
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    && rm -rf /var/lib/apt/lists/*

# Copy and install Python requirement modules
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the remaining project application files over
COPY . .

# Expose the standard interface port for Streamlit
EXPOSE 8501

# Boot command to run the engine inside container mode
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]