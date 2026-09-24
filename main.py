from collections import Counter
from typing import Any, Dict, List
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from nltk.stem import PorterStemmer
from pydantic import BaseModel
import spacy
from spacy import displacy

app = FastAPI(title="NLP Analysis Dashboard")
templates = Jinja2Templates(directory="templates")

# Load NLP models
nlp = spacy.load("en_core_web_sm")
stemmer = PorterStemmer()

class TextRequest(BaseModel):
    text: str

@app.get("/", response_class=HTMLResponse)
async def serve_dashboard(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/api/analyze")
async def analyze_text(payload: TextRequest) -> Dict[str, Any]:
    text = payload.text.strip()
    if not text:
        return {}

    doc = nlp(text)

    # 1. Named-Entity Relationship (Entities + Syntactic context/relation)
    entities = []
    for ent in doc.ents:
        entities.append({
            "entity": ent.text,
            "label": ent.label_,
            "description": spacy.explain(ent.label_) or ent.label_,
            "root_dep": ent.root.dep_,
            "root_head": ent.root.head.text
        })

    # 2. POS Tagging
    pos_tags = []
    pos_coarse_counts = Counter()
    for token in doc:
        pos_tags.append({
            "token": token.text,
            "pos": token.pos_,
            "tag": token.tag_,
            "description": spacy.explain(token.tag_) or token.pos_
        })
        pos_coarse_counts[token.pos_] += 1

    # 3. POS Distribution
    total_tokens = len(doc) if len(doc) > 0 else 1
    pos_distribution = [
        {
            "pos": pos,
            "count": count,
            "percentage": round((count / total_tokens) * 100, 1),
            "description": spacy.explain(pos) or pos
        }
        for pos, count in pos_coarse_counts.most_common()
    ]

    # 4. Lemmatization
    lemmas = [
        {"token": token.text, "lemma": token.lemma_}
        for token in doc if not token.is_punct and not token.is_space
    ]

    # 5. Stemming (using PorterStemmer)
    stems = [
        {"token": token.text, "stem": stemmer.stem(token.text)}
        for token in doc if not token.is_punct and not token.is_space
    ]

    # 6. Morphology
    morphology = [
        {
            "token": token.text,
            "features": str(token.morph) if str(token.morph) else "None"
        }
        for token in doc if not token.is_punct and not token.is_space
    ]

    # 7. Dependencies (style=dep SVG)
    dep_svg = displacy.render(doc, style="dep", jupyter=False, options={"compact": False, "distance": 100})

    return {
        "entities": entities,
        "pos_tags": pos_tags,
        "pos_distribution": pos_distribution,
        "lemmas": lemmas,
        "stems": stems,
        "morphology": morphology,
        "dep_svg": dep_svg
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main.py:app", host="127.0.0.1", port=8000, reload=True)
