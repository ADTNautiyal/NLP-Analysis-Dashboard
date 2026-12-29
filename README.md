# NLP Analysis Dashboard

An interactive Natural Language Processing (NLP) dashboard built with **Python, FastAPI, spaCy, and NLTK**. It analyzes text and presents linguistic information through an organized web interface.

## Overview

The NLP Analysis Dashboard allows users to enter text and explore how a natural language processing pipeline interprets it.

It performs token-level analysis, identifies named entities, examines grammatical structures, and visualizes syntactic relationships using spaCy's displaCy visualization engine.

## Features

The application provides seven NLP analysis modules:

1. **Named Entity Recognition (NER)** – Identifies entities such as organizations, people, locations, and monetary values, along with their labels and dependency context.

2. **Part-of-Speech (POS) Tagging** – Identifies grammatical categories and detailed tags for individual tokens.

3. **POS Distribution** – Displays the frequency and percentage distribution of grammatical categories.

4. **Lemmatization** – Converts words into their base dictionary forms.

5. **Stemming** – Reduces words to their root stems using NLTK's Porter Stemmer.

6. **Morphological Analysis** – Displays grammatical and morphological features of individual tokens.

7. **Dependency Parsing** – Visualizes syntactic relationships between words using spaCy's displaCy SVG renderer.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API framework |
| spaCy | NLP processing and linguistic analysis |
| NLTK | Stemming |
| Pydantic | Request validation |
| Jinja2 | HTML template rendering |
| HTML, CSS, JavaScript | Frontend dashboard |
| Uvicorn | ASGI server |

## Project Structure

```text
nlp-project/
│
├── templates/
│   └── index.html          # Interactive NLP dashboard
│
├── cloudflared/            # Cloudflare Tunnel files
│
├── main.py                 # FastAPI application and NLP pipeline
│
├── requirements.txt        # Project dependencies
│
└── README.md               # Project documentation
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ADTNautiyal/nlp-project.git

cd nlp-project
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

This also installs the spaCy English language model (`en_core_web_sm`) specified in the requirements file.

### 5. Start the application

```bash
uvicorn main:app --reload
```

### 6. Open the dashboard

Visit:

```text
http://127.0.0.1:8000
```

Enter your text in the input area and click **Process Text** to explore the NLP analysis results.

## API Endpoint

The application exposes a text analysis endpoint.

**POST** `/api/analyze`

Example request:

```json
{
  "text": "Apple Inc. is acquiring a startup in London for $1 billion."
}
```

The API returns structured results containing:

- Named entities
- POS tags
- POS distribution
- Lemmas
- Stems
- Morphological features
- Dependency visualization (SVG)

## Example Input

```text
Apple Inc. is acquiring a startup in London for $1 billion.
```

The dashboard analyzes the sentence and displays the identified entities, grammatical structure, word transformations, and syntactic relationships.

## Future Improvements

- Add support for multiple languages.
- Introduce sentiment analysis.
- Add keyword extraction and text summarization.
- Support document and file uploads.
- Improve dashboard visualizations.
- Add downloadable analysis reports.

## Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork the repository and submit a pull request.

## License

No license has currently been specified for this project.

---

**Developed by [ADTNautiyal](https://github.com/ADTNautiyal)**

