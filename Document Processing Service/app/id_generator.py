import uuid

def generate_contract_id() -> str:
    return str(uuid.uuid4())

def generate_clause_id() -> str:
    return str(uuid.uuid4())