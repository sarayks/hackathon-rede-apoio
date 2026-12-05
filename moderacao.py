import re

PALAVRAS_OFENSIVAS = [r"\bidi[o0]ta\b", r"\bburr[oa]\b", r"\blixo\b", r"\bodeio\b", r"\bmerda\b", r"\bdesgra[cç]a\b"]
PALAVRAS_RISCO = [r"\bsuicid", r"\bme matar\b", r"\bdesistir de tudo\b", r"\bsem sa[ií]da\b", r"\bautomutila", r"\bn[aã]o aguento mais viver\b"]

def analisar_mensagem(texto: str) -> tuple[str, str]:
    texto_limpo = texto.lower()

    for padrao in PALAVRAS_RISCO:
        if re.search(padrao, texto_limpo):
            alerta = (
                "\n=======================================================\n"
                "[ALERTA DE APOIO URGENTE]\n"
                "Você não está sozinho. Procure ajuda gratuita agora:\n"
                "-> Ligue 188 (CVV - 24h, ligação gratuita)\n"
                "-> Chat online: https://www.cvv.org.br\n"
                "=======================================================\n"
            )
            return "RISCO", alerta

    for padrao in PALAVRAS_OFENSIVAS:
        if re.search(padrao, texto_limpo):
            return "BLOQUEADO", "[SISTEMA] Mensagem bloqueada por conter termos ofensivos."

    return "OK", ""