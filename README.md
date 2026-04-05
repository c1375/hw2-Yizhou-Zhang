# HW2 - E-Commerce Customer Support Auto-Reply System

## Overview
A GenAI-powered prototype that automatically generates professional customer support responses for an e-commerce platform using Google Gemini API.

## Business Workflow
- **Task**: Automatically draft customer support replies based on customer inquiries/complaints
- **User**: Customer service representatives or an automated reply system
- **Input**: Customer message (complaint, question, or request)
- **Output**: Professional, empathetic, and actionable customer support response
- **Why automate**: Reduces response time, maintains consistent tone and quality, and allows human agents to focus on complex cases

## Setup

### Requirements
```bash
pip install google-genai
```

### API Key
Set your Gemini API key as an environment variable:
```bash
export GEMINI_API_KEY="your-api-key-here"
```

### Run
```bash
python app.py
```

## Files
- `app.py` - Main application script
- `prompts.md` - Prompt iteration history
- `eval_set.json` - Evaluation test cases
- `report.md` - Final report

## Video Walkthrough
[Watch the demo video](https://youtu.be/XXclr4Tbh4o)
