import uuid

def gerar_id_temporario(perfil: str) -> str:
    codigo = uuid.uuid4().hex[:6]
    return f"{perfil.capitalize()}-{codigo}"