import spacy
nlp = spacy.load("en_core_web_sm")

def extract_company(text):
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ in ["ORG", "GPE"]:
            return ent.text
    return None
