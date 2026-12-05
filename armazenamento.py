import json
import os

ARQUIVO_SESSAO = "sessao_ativa.json"

def iniciar_sessao():
    with open(ARQUIVO_SESSAO, "w", encoding="utf-8") as f:
        json.dump({"mensagens": []}, f, ensure_ascii=False, indent=2)

def salvar_mensagem(remetente_id: str, texto: str):
    if not os.path.exists(ARQUIVO_SESSAO):
        iniciar_sessao()
    with open(ARQUIVO_SESSAO, "r+", encoding="utf-8") as f:
        dados = json.load(f)
        dados["mensagens"].append({"de": remetente_id, "texto": texto})
        f.seek(0)
        json.dump(dados, f, ensure_ascii=False, indent=2)

def ler_mensagens() -> list:
    if not os.path.exists(ARQUIVO_SESSAO):
        return []
    with open(ARQUIVO_SESSAO, "r", encoding="utf-8") as f:
        return json.load(f).get("mensagens", [])

def encerrar_e_apagar_sessao():
    if os.path.exists(ARQUIVO_SESSAO):
        os.remove(ARQUIVO_SESSAO)