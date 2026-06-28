# 🧠 EconChain AI

### Offline Economic & Supply Chain Intelligence Platform

![License](https://img.shields.io/badge/License-GPLv3-blue.svg)
![Python](https://img.shields.io/badge/Python-3.11+-green.svg)
![Offline](https://img.shields.io/badge/Offline-First-success.svg)
![CPU](https://img.shields.io/badge/CPU-Only-orange.svg)

---

# 📖 Overview

**EconChain AI** is an **offline-first, CPU-powered AI application** that transforms unstructured economic and supply chain documents into structured, actionable business intelligence.

Organizations often deal with large volumes of government policies, trade reports, invoices, shipping documents, logistics reports, and economic news. Reading these documents manually is time-consuming, and identifying relationships between them is even more difficult.

EconChain AI automates this process by extracting meaningful information, organizing it into structured datasets, identifying relationships between economic events and supply chain activities, and storing everything locally for future analysis—all without requiring an internet connection.

The entire application runs locally using open-source technologies, making it suitable for secure environments where cloud services cannot be used.

---

# ❓ Problem Statement

Businesses, analysts, and researchers receive information from multiple sources every day:

* Government policy documents
* Economic reports
* Trade notifications
* Shipping invoices
* Purchase orders
* Logistics documents
* News articles
* Scanned images

These documents contain valuable information, but they are:

* Unstructured
* Difficult to search
* Time-consuming to analyze
* Spread across multiple files
* Hard to connect with one another

Most AI solutions depend on cloud services, making them unsuitable for offline or privacy-sensitive environments.

---

# 💡 Solution

EconChain AI converts unstructured documents into structured business intelligence using local AI.

The application:

* Extracts text from PDFs and images.
* Understands the document using a local Small Language Model (SLM).
* Identifies economic and supply chain entities.
* Performs relationship and risk analysis.
* Stores structured information in a local SQLite database.
* Allows users to search and analyze their own data through an interactive dashboard.

Everything happens locally on the user's computer without internet access.

---

# 🎯 Objectives

* Build an AI application that works completely offline.
* Convert unstructured documents into structured JSON.
* Identify economic events and supply chain information.
* Analyze relationships between extracted entities.
* Generate business risk insights.
* Store data securely for each user.
* Provide fast local search and visualization.

---

# 🚀 Key Features

## 🔐 Offline User Authentication

* User Registration
* Secure Login
* Password Hashing
* Personal Workspace
* User-specific Data Storage

---

## 📂 Multi-format Document Upload

Supports:

* PDF Documents
* Scanned PDFs
* Images
* Plain Text

---

## 📝 OCR Processing

Automatically extracts text from:

* Scanned Documents
* Images
* Invoices
* Government Notices

using **Tesseract OCR**.

---

## 🤖 Local AI Processing

Uses a quantized Small Language Model running locally with **llama.cpp**.

The AI extracts:

* Economic Events
* Government Policies
* Companies
* Suppliers
* Buyers
* Products
* Countries
* Dates
* Monetary Values
* Industries

---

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

---

## ⚠ Risk Analysis

Automatically estimates potential business risks such as:

* Shipment Delay
* Supply Chain Disruption
* Export Restrictions
* Inflation Impact
* Trade Risks

---

## 🗄 Local Database

Stores structured information inside SQLite.

Each user has their own private workspace where all uploaded documents and extracted information are stored separately.

---

## 📊 Interactive Dashboard

Users can:

* Upload documents
* View extracted information
* Search previous records
* Browse economic events
* View risk assessments
* Export structured JSON

---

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

---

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

---

# 💻 How It Works

### Step 1 — User Authentication

Users create a local account or log in using previously created credentials. Passwords are securely hashed and stored in SQLite.

---

### Step 2 — Upload Documents

Users upload PDFs, images, scanned documents, or text files.

---

### Step 3 — Text Extraction

* PDFs → PyMuPDF
* Images → Tesseract OCR

The extracted text is cleaned and prepared for AI processing.

---

### Step 4 — AI Analysis

The local language model analyzes the document and extracts structured information including economic events, companies, suppliers, products, industries, and dates.

---

### Step 5 — Relationship & Risk Analysis

The system connects extracted entities and estimates potential business risks.

---

### Step 6 — Data Storage

All extracted information is stored in a local SQLite database and linked to the logged-in user.

---

### Step 7 — Dashboard

Users can search, analyze, and export their data whenever they log in again.

---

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

---

# 🔒 Privacy

EconChain AI is designed with privacy in mind.

* No cloud APIs
* No internet required
* No external data transmission
* All processing is performed locally
* User data remains on the user's device

---

# 📜 License

This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)**.

---

# 🎯 Hackathon Compliance

✅ Offline-First

✅ CPU-Only Inference

✅ Local AI Models

✅ Open Source

✅ No External APIs

✅ Structured Data Extraction

✅ SQLite Local Storage

✅ User Authentication

---

# 🔮 Future Enhancements

* Knowledge Graph Visualization
* Interactive Timeline
* Supply Chain Network Mapping
* Semantic Search
* AI-generated Business Insights
* Multi-language Document Support
* Advanced Analytics Dashboard

---

# 👥 Team

**Project Name:** EconChain AI

Developed as part of the **CPU-First Offline AI Hackathon**.

---

> **EconChain AI transforms unstructured economic and supply chain documents into structured, searchable, and actionable intelligence—completely offline, securely, and efficiently using local AI.**
