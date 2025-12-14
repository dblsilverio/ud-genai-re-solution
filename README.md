# Udacity - GenAI Nanodegree

## Building Generative AI Solutions

### HomeMatch - AI-Powered Real Estate Agent

HomeMatch is an intelligent real estate recommendation system that uses RAG (Retrieval-Augmented Generation) to match buyers with their ideal properties in Rio de Janeiro.

**How it works:**

1. **User Preferences Collection**: The system asks buyers about their budget, desired bedrooms/bathrooms, location preferences, lifestyle needs, and property type.

2. **Semantic Search**: User preferences are converted into embeddings and compared against a vector database containing 40 real estate listings. The system uses sentence-transformers to find properties that semantically match the buyer's requirements.

3. **AI Agent Recommendation**: Retrieved properties are passed to a LangChain powered Real Estate Agent (GPT 3.5 turbo) that acts as an experienced realtor. The agent analyzes the matches and provides personalized recommendations, explaining why each property suits the client's needs and highlighting lifestyle benefits.

4. **Personalized Output**: The agent delivers persuasive, professional recommendations that help buyers make informed decisions about their dream home.

**Tech Stack**:
* ChromaDB for vector storage
* Sentence-Transformers for embeddings
* LangChain for orchestration
* OpenAI GPT-3.5-turbo for natural language generation.

## Data Source

The project uses a synthetic dataset of real estate listings from Rio de Janeiro, Brazil (`real_estate_listings.csv`). The dataset contains 40 property listings across various neighborhoods, generated using Claude Sonnet 4.5.

## Setup & Run

Install dependencies using [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Execute Jupyter Notebook

```bash
jupyter notebook
```
