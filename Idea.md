Harmonic Mixing Copilot
Applied AI Engineering Project

1. Project Overview

Build an AI-powered DJ set planning assistant that uses machine learning, audio-feature similarity, and an LLM agent to help users discover compatible House music tracks and construct harmonically coherent DJ sets.

Users can describe the type of set they want in natural language, receive track recommendations, explore musical similarities, and get explanations for why tracks work together.

Objective: Build a practical, intermediate-level Applied AI project that demonstrates skills relevant to AI Engineering roles at companies like Palantir, Databricks, and OpenAI.

Timeline: 1–2 weeks, with opportunities for future expansion.

2. Dataset

Kaggle dataset containing House music metadata and audio-derived features.

File	Rows	Content
tracks.csv	7,757	Track metadata, Mixed In Key labels, Harmoniq predictions
features.csv	7,706	72 numerical audio features per track

Additional context:

4,461 artists and 1,524 record labels.
Releases from 2008–2024.
BPM range: 83–156.
Library A: 1,761 tracks.
Library B: 5,996 tracks.

First step: Inspect CSV headers, data quality, missing values, and available metadata.

3. Core Components
A. Machine Learning
Train a musical key classifier using the 72 audio features.
Start with Logistic Regression and Random Forest or XGBoost.
Generate key predictions and probability scores.
Explore feature importance and SHAP for explainability.
Evaluate confidence calibration and investigate disagreements between existing key labels.
Avoid data leakage through library-based evaluation splits where appropriate.
B. Music Similarity & Retrieval
Normalize and weight audio features.
Calculate cosine similarity between tracks.
Build a similarity graph connecting each track to its closest neighbors.
Implement hybrid retrieval using Camelot compatibility, available BPM data, and audio similarity.
Explore FAISS for local vector search.
C. AI Assistant / Tool-Calling Agent

Build a natural-language assistant using a small local LLM through Ollama or MLX.

Give the agent access to Python tools rather than feeding the entire dataset into its context.

Initial tools:
```
search_tracks()
find_similar_tracks()
explain_compatibility()
build_set()
```

Example requests:

Build a 45-minute melodic House set.
Find tracks compatible with a selected song.
Find something similar but with more bass.
Explain why two tracks work together.
D. Evaluation Harness

Build a repeatable evaluation framework.

Deterministic checks:

Camelot compatibility.
BPM tolerance, when available.
No duplicate tracks.
Requested set length.

AI evaluation:

Instruction following.
Tool selection accuracy.
Recommendation and explanation quality.
Handling missing metadata and uncertainty.

Compare 2–3 LLMs on quality, latency, and cost using a fixed prompt suite.

E. Interactive Application

Build a lightweight Streamlit application featuring:

Natural-language DJ set planning.
Track search and recommendations.
Interactive music similarity graph.
Camelot key visualization.
Generated tracklists with compatibility explanations.
4. Initial Tech Stack
Area	Technology
Language / Data	Python, Pandas
ML	Scikit-learn, XGBoost
Similarity Search	Cosine Similarity, FAISS
LLM	Qwen 2.5 3B / Llama 3.2 3B
Inference	Ollama / MLX
Agent	Python tool calling
Frontend	Streamlit
Backend	FastAPI (if needed)
Evaluation	Pytest, custom evaluation suite
Deployment	Docker (optional initially)
5. Future Enhancements

Keep the initial implementation focused. Potential future additions:

React and TypeScript frontend.
Advanced Camelot wheel and draggable tracklist.
PostgreSQL with pgvector.
MCP server exposing music tools.
Cloud deployment.
Langfuse / OpenTelemetry for tracing and observability.
More advanced recommendation models and musical energy progression.
6. Portfolio Objectives

The project should demonstrate practical experience with:

Python and machine learning.
LLM integration and agent design.
Tool calling and hybrid retrieval.
Model evaluation and explainability.
Data processing and handling missing information.
System architecture and engineering trade-offs.
Building an end-to-end AI application.

Document key architectural decisions, model comparisons, evaluation results, and limitations.

Definition of success: A working AI DJ copilot that can retrieve tracks, explain harmonic compatibility, and generate a validated DJ set through natural-language interaction.