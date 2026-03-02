from fastapi import FastAPI, UploadFile, File, HTTPException
from app.pdf_parser import extract_pdf_text
from app.docx_parser import extract_docx_text
from app.normalizer import normalize_text
from app.clause_splitter import split_into_clauses
from app.id_generator import generate_contract_id, generate_clause_id
import os

app = FastAPI(title="Document Processing Service")

@app.get("/health")
def health():
    return {"status": "Document Processing Service is Running!!!"}

@app.post("/parse-contract")
async def parse_contract(file: UploadFile = File(...)):
    filename = file.filename.lower()

    if not (filename.endswith(".pdf") or filename.endswith(".docx")):
        raise HTTPException(status_code=400, detail="Only PDF or DOCX supported")

    temp_path = f"temp_{file.filename}"

    try:
        with open(temp_path, "wb") as f:
            f.write(await file.read())

        # Extract text
        if filename.endswith(".pdf"):
            raw_text = extract_pdf_text(temp_path)
        else:
            raw_text = extract_docx_text(temp_path)

        normalized_text = normalize_text(raw_text)
        clauses = split_into_clauses(normalized_text)

        contract_id = generate_contract_id()

        output_clauses = [
            {
                "clause_id": generate_clause_id(),
                "text": clause
            }
            for clause in clauses
        ]

        return {
            "contract_id": contract_id,
            "clauses": output_clauses
        }

    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)