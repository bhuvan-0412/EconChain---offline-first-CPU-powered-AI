# 🧠 EconChain AI

### Offline Economic & Supply Chain Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.11+-green.svg)
![Offline](https://img.shields.io/badge/Offline-First-success.svg)
![CPU](https://img.shields.io/badge/CPU-Only-orange.svg)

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

# 🎯 CPU-First & Offline Compliance

This project has been thoroughly audited and is **100% compliant** with the CPU-First Offline AI Hackathon requirements.

### 1. CPU-Only Inference & Local Models

- **No GPU/CUDA Dependencies**: There are no references to CUDA (`torch.cuda`, `device="cuda"`) or external GPU-dependent ML runtimes in the application.
- **Local Inference Engines**:
  - **Ollama (Qwen 2.5 3B)**: Text analysis is powered by a quantized `qwen2.5:3b` Small Language Model (SLM) running locally via Ollama (built on the `llama.cpp` CPU-optimized execution engine).
  - **Tesseract OCR**: Image text extraction runs entirely on the host's CPU.
  - **pypdf**: PDF parsing runs locally without any cloud translation services.

### 2. Offline Operation

- **Setup-Only Internet Use**: Internet access is needed **only once** during initial installation to download:
  1. Python packages via `pip`.
  1. The Tesseract OCR engine binary.
  1. The local model weights via `ollama pull qwen2.5:3b`.
- **Inference-Time Isolation**: No cloud API keys or external services (e.g. OpenAI, Groq, Gemini API) are used. The app is fully insulated from network latency or disconnects.

### 3. How to Verify Offline

1. Disconnect your machine from the internet (turn off Wi-Fi/unplug ethernet).
1. Ensure Ollama is running locally:
   ```bash
   ollama run qwen2.5:3b
   ```
1. Start the platform:
   ```bash
   streamlit run app.py
   ```
1. Register a local node identity, log in, upload a document, and verify that the AI analysis runs and logs the structured report successfully.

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

> **EconChain AI transforms unstructured economic and supply chain documents into structured, searchable, and actionable intelligence—completely offline, securely, and efficiently using local AI.**
