# 🧠 EconChain AI

### Offline Economic & Supply Chain Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.11+-green.svg)
![Offline](https://img.shields.io/badge/Offline-First-success.svg)
![CPU](https://img.shields.io/badge/CPU-Only-orange.svg)

______________________________________________________________________

## How to Run Locally

Prerequisites: Python 3.12+, [llama.cpp](https://github.com/ggerganov/llama.cpp) installed (provides `llama-server`)

**Model:** Download a GGUF model (e.g. `meta-llama-3.1-8b.Q4_K_M.gguf` or `qwen2.5-3b.Q4_K_M.gguf`) and place it on your machine.

```bash
# 1. Clone and enter the repo
cd /path/to/EconChain

# 2. Create and activate virtual environment
python3.12 -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the LLM server (llama-server from llama.cpp)
llama-server -m /path/to/your-model.gguf --port 8080 --host 127.0.0.1 -c 2048 -n 512

# 5. In a second terminal, start the Streamlit app
streamlit run app.py --server.headless true
```

Open http://localhost:8501 in your browser.

> **Note:** The LLM server (`llama-server`) must be running on port 8080 **before** uploading documents. The app shows a warning on the Upload page if the server is unreachable.

______________________________________________________________________

# 📖 Overview

**EconChain AI** is an **offline-first, CPU-powered AI application** that transforms unstructured economic and supply chain documents into structured, actionable business intelligence.

Organizations often deal with large volumes of government policies, trade reports, invoices, shipping documents, logistics reports, and economic news. Reading these documents manually is time-consuming, and identifying relationships between them is even more difficult.

EconChain AI automates this process by extracting meaningful information, organizing it into structured datasets, identifying relationships between economic events and supply chain activities, and storing everything locally for future analysis—all without requiring an internet connection.

The entire application runs locally using open-source technologies, making it suitable for secure environments where cloud services cannot be used.

______________________________________________________________________

# ❓ Problem Statement

Businesses, analysts, and researchers receive information from multiple sources every day:

- Government policy documents
- Economic reports
- Trade notifications
- Shipping invoices
- Purchase orders
- Logistics documents
- News articles
- Scanned images

These documents contain valuable information, but they are:

- Unstructured
- Difficult to search
- Time-consuming to analyze
- Spread across multiple files
- Hard to connect with one another

Most AI solutions depend on cloud services, making them unsuitable for offline or privacy-sensitive environments.

______________________________________________________________________

# 💡 Solution

EconChain AI converts unstructured documents into structured business intelligence using local AI.

The application:

- Extracts text from PDFs and images.
- Understands the document using a local Small Language Model (SLM).
- Identifies economic and supply chain entities.
- Performs relationship and risk analysis.
- Stores structured information in a local SQLite database.
- Allows users to search and analyze their own data through an interactive dashboard.

Everything happens locally on the user's computer without internet access.

______________________________________________________________________

# 🎯 Objectives

- Build an AI application that works completely offline.
- Convert unstructured documents into structured JSON.
- Identify economic events and supply chain information.
- Analyze relationships between extracted entities.
- Generate business risk insights.
- Store data securely for each user.
- Provide fast local search and visualization.

______________________________________________________________________

# 🚀 Key Features

## 🔐 Offline User Authentication

- User Registration
- Secure Login
- Password Hashing
- Personal Workspace
- User-specific Data Storage

______________________________________________________________________

## 📂 Multi-format Document Upload

Supports:

- PDF Documents
- Scanned PDFs
- Images
- Plain Text

______________________________________________________________________

## 📝 OCR Processing

Automatically extracts text from:

- Scanned Documents
- Images
- Invoices
- Government Notices

using **Tesseract OCR**.

______________________________________________________________________

## 🤖 Local AI Processing

Uses a quantized Small Language Model running locally with **llama.cpp**.

The AI extracts:

- Economic Events
- Government Policies
- Companies
- Suppliers
- Buyers
- Products
- Countries
- Dates
- Monetary Values
- Industries

______________________________________________________________________

## 🔗 Relationship Analysis

Instead of storing isolated information, EconChain AI connects related entities.

Example:

Government Policy

↓

Steel Industry

↓

Supplier

↓

Shipment

↓

Manufacturer

↓

Business Impact

______________________________________________________________________

## ⚠ Risk Analysis

Automatically estimates potential business risks such as:

- Shipment Delay
- Supply Chain Disruption
- Export Restrictions
- Inflation Impact
- Trade Risks

______________________________________________________________________

## 🗄 Local Database

Stores structured information inside SQLite.

Each user has their own private workspace where all uploaded documents and extracted information are stored separately.

______________________________________________________________________

## 📊 Interactive Dashboard

Users can:

- Upload documents
- View extracted information
- Search previous records
- Browse economic events
- View risk assessments
- Export structured JSON

______________________________________________________________________

# 🏗 Application Workflow

```text
User Login/Register
        │
        ▼
Upload PDF / Image / Text
        │
        ▼
Text Extraction
(PyMuPDF / Tesseract OCR)
        │
        ▼
Text Cleaning
        │
        ▼
Local AI Processing
(llama.cpp + Quantized SLM)
        │
        ▼
Structured JSON Extraction
        │
        ▼
Relationship Analysis
        │
        ▼
Risk Analysis
        │
        ▼
Store in SQLite
(User-specific Database)
        │
        ▼
Dashboard & Search
```

______________________________________________________________________

# 🛠 Technology Stack

| Technology           | Purpose                  |
| -------------------- | ------------------------ |
| Streamlit            | User Interface           |
| Python               | Core Application Logic   |
| SQLite               | Local Database           |
| Tesseract OCR        | Extract Text from Images |
| PyMuPDF              | Read PDF Documents       |
| llama.cpp            | Run AI Models on CPU     |
| Quantized GGUF Model | Local Language Model     |
| bcrypt               | Secure Password Hashing  |
| Pillow               | Image Processing         |

______________________________________________________________________

# 💻 How It Works

### Step 1 — User Authentication

Users create a local account or log in using previously created credentials. Passwords are securely hashed and stored in SQLite.

______________________________________________________________________

### Step 2 — Upload Documents

Users upload PDFs, images, scanned documents, or text files.

______________________________________________________________________

### Step 3 — Text Extraction

- PDFs → PyMuPDF
- Images → Tesseract OCR

The extracted text is cleaned and prepared for AI processing.

______________________________________________________________________

### Step 4 — AI Analysis

The local language model analyzes the document and extracts structured information including economic events, companies, suppliers, products, industries, and dates.

______________________________________________________________________

### Step 5 — Relationship & Risk Analysis

The system connects extracted entities and estimates potential business risks.

______________________________________________________________________

### Step 6 — Data Storage

All extracted information is stored in a local SQLite database and linked to the logged-in user.

______________________________________________________________________

### Step 7 — Dashboard

Users can search, analyze, and export their data whenever they log in again.

______________________________________________________________________

# 📁 Project Structure

```text
econchain-ai/

│── app.py
│── README.md
│── SPEC.md
│── LICENSE
│── requirements.txt

├── auth/
├── database/
├── services/
├── models/
├── uploads/
├── utils/
```

______________________________________________________________________

# 🔒 Privacy

EconChain AI is designed with privacy in mind.

- No cloud APIs
- No internet required
- No external data transmission
- All processing is performed locally
- User data remains on the user's device

______________________________________________________________________

# 📜 License

![License](https://img.shields.io/badge/License-GPLv3-blue.svg)
This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)**.

______________________________________________________________________

# 🎯 Offline & CPU-First Compliance

This project has been thoroughly audited and is **100% compliant** with the CPU-First Offline AI Hackathon requirements.

### 1. Fully Local Execution Stack

Everything in EconChain AI runs entirely on the host machine:

- **Inference**: Powered by local [Ollama](https://ollama.com) running the quantized `qwen2.5:3b` Small Language Model (SLM), optimized for CPU-only execution (via `llama.cpp`).
- **OCR (Optical Character Recognition)**: Powered by `pytesseract` interface linking directly to a local installation of the Tesseract OCR engine.
- **PDF Parsing**: Powered by `pypdf` which processes document layouts locally.
- **Database & Storage**: Powered by an isolated local SQLite ledger (`econchain.db`).

### 2. Zero External Network Requests

During normal runtime operations (authentication, document parsing, OCR text extraction, LLM structuring, and history dashboard browsing), **absolutely zero data or network calls leave the local machine**. The application relies exclusively on communicating with the local Ollama API service over a localhost interface (`http://localhost:11434`).

### 3. Step-by-Step Offline Verification

To verify the 100% offline nature of EconChain AI:

1. **Disconnect Internet**: Turn off your computer's Wi-Fi or unplug the ethernet cable.
1. **Start Ollama Locally**: Make sure the local Ollama service is active and the model is loaded:
   ```bash
   ollama run qwen2.5:3b
   ```
1. **Boot the Web Platform**: Spin up the Streamlit frontend:
   ```bash
   streamlit run app.py
   ```
1. **Run an Extraction**: Open the browser, register a test account, log in, upload a shipping invoice/news document, and start the AI Analysis. Verify that the extraction completes successfully, generates a structured intelligence report, and logs it to the user database—all with no internet access.

______________________________________________________________________

### 3.5 Docker Deployment (Self-Contained Offline Image)

For hosting on cloud platforms (e.g., Render, Railway, Hugging Face Spaces) or for single-command local sandbox execution, the repository includes a self-contained `Dockerfile` that packages both the Streamlit web application and the local Ollama service with the `qwen2.5:3b` model built-in.

#### Resource Requirements

- **CPU**: Multi-core CPU (recommended 2+ cores).
- **RAM**: Minimum **4 GB RAM** is required to run the `qwen2.5:3b` model (approx. 2 GB) alongside the Streamlit and Tesseract system dependencies.
- **Disk Space**: The final image size is approx. 3.5 - 4.0 GB due to the embedded model weights.

#### Build the Self-Contained Image

To build the Docker image with the model baked-in, run:

```bash
docker build -t econchain-ai:latest .
```

*(Note: During the build process, a temporary Ollama instance is spun up to pull the `qwen2.5:3b` model, meaning this step requires internet access once. The resulting image can run completely offline.)*

#### Run the Container Locally

To run the built container:

```bash
docker run -p 8501:8501 econchain-ai:latest
```

After the container starts, open your browser and navigate to `http://localhost:8501` to use the application. The container will automatically boot the Ollama service, verify the model, and launch Streamlit.

______________________________________________________________________

### 4. Input & Output Handling

- **Supported Inputs**:

  - **PDFs**: Structured/unstructured text documents (extracted using local `pypdf`).
  - **Images**: `PNG`, `JPG`, `JPEG` (processed using local `pytesseract` OCR).
  - *Note: Audio/Video file ingestion is currently unsupported.*

- **Clean Structured Outputs (SQLite & JSON)**:
  Unstructured text is transformed into strict JSON schema blocks and saved directly to a local user-specific SQLite database (`econchain.db`).

  **Example Input (Unstructured Text):**

  > "EconChain logistics reports: Acme Corp shipped 100 metric tons of steel from India to the USA on June 15, 2026. The shipment experienced a 3-day port delay due to local customs disputes."

  **Example Output (Structured JSON Database Record):**

  ```json
  {
    "summary": "Acme Corp shipment of steel from India to USA experienced a 3-day port delay.",
    "entities": ["Acme Corp", "steel"],
    "countries": ["India", "USA"],
    "companies": ["Acme Corp"],
    "products": ["steel"],
    "economic_indicators": ["100 metric tons"],
    "supply_chain": ["Acme Corp -> steel shipment"],
    "risks": ["3-day port delay", "customs disputes"],
    "recommendations": ["Establish alternative port routings to mitigate customs delays."],
    "risk_level": "MEDIUM"
  }
  ```

______________________________________________________________________

# 🔮 Future Enhancements

- Knowledge Graph Visualization
- Interactive Timeline
- Supply Chain Network Mapping
- Semantic Search
- AI-generated Business Insights
- Multi-language Document Support
- Advanced Analytics Dashboard

______________________________________________________________________

# 👥 Team

**Project Name:** EconChain AI

Developed as part of the **CPU-First Offline AI Hackathon**.

______________________________________________________________________

# 🚀 How to Deploy in Production

EconChain AI employs a **decoupled deployment architecture** to run in production cloud environments, separating the stateless serverless layer from the stateful UI and database layer.

## 1. Vercel Serverless Gateway (Stateless)
The repository contains a Vercel-compatible gateway:
* **Vercel Routing**: Configured in `vercel.json` to forward incoming traffic.
* **Serverless Entrypoint**: `api/index.py` boots a lightweight Flask service showing a landing page and redirecting `/dashboard` traffic to the running Streamlit service.
* **Deploy to Vercel**: Connect your GitHub repository to Vercel and set:
  * `STREAMLIT_APP_URL`: The URL of your running Streamlit application.

## 2. Render Persistent App & Database (Stateful)
Because Streamlit requires persistent WebSocket connections and a running Python process, it should be deployed on a PaaS provider like Render or Railway.
* **Render Blueprint**: The `render.yaml` configuration auto-provisions a managed PostgreSQL database and a Streamlit web service.
* **Deploy to Render**: 
  1. Upload this repository to GitHub.
  2. Create a new **Blueprint Instance** on Render.
  3. Select this repository and click **Apply**.
  4. Ensure your remote LLM URL is configured under `LLAMA_SERVER_URL` in the environment variables (e.g. pointing to a hosted Ollama, llama.cpp, or OpenAI-compatible endpoint).

______________________________________________________________________

> **EconChain AI transforms unstructured economic and supply chain documents into structured, searchable, and actionable intelligence—completely offline, securely, and efficiently using local AI.**

