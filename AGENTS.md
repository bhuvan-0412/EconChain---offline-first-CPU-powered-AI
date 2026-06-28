# EconChain AI — Intelligent Agents Architecture

This document outlines how the local AI intelligence framework works.

## Core Processing Agent
The system utilizes a local **Ollama** runtime environment executing the **Qwen 2.5 3B** language model configuration.

## Agent System Workflow
1. **Extraction Layer:** PyMuPDF parses digital layout text blocks, while Tesseract OCR processes raw image pixels into clean strings.
2. **Structuring Engine:** The cleaned text is formatted inside a protective prompt template block and sent locally via an HTTP request.
3. **JSON Enforcer Loop:** The local model evaluates the text content and automatically matches its findings to our standard data categories (companies, countries, indicators, risks).
4. **Data Ledger Base:** The structured output is validated and stored permanently inside an isolated local SQLite ledger.