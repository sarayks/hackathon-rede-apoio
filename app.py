import os
import json
from flask import Flask, render_template, request, redirect, session, jsonify
from anonimato import gerar_id_temporario
from moderacao import analisar_mensagem
from armazenamento import iniciar_sessao, salvar_mensagem, ler_mensagens, encerrar_e_apagar_sessao

app = Flask(__name__)
app.secret_key = os.urandom(24)

@app.route("/")
def index():
    user_id = session.get("user_id")
    status = session.pop("status", None)
    mensagens = ler_mensagens() if user_id else []
    return render_template("index.html", user_id=user_id, mensagens=mensagens, status=status)

@app.route("/entrar/<perfil>")
def entrar(perfil):
    session["user_id"] = gerar_id_temporario(perfil)
    if not os.path.exists("sessao_ativa.json"):
        iniciar_sessao()
    return redirect("/")

@app.route("/mensagens")
def get_mensagens():
    if not session.get("user_id"):
        return jsonify([])
    return jsonify(ler_mensagens())

@app.route("/enviar", methods=["POST"])
def enviar():
    user_id = session.get("user_id")
    texto = request.form.get("mensagem", "").strip()
    if user_id and texto:
        status, _ = analisar_mensagem(texto)
        session["status"] = status
        if status == "RISCO":
            salvar_mensagem(user_id, f"[ALERTA ACIONADO] {texto}")
        elif status == "OK":
            salvar_mensagem(user_id, texto)
    return redirect("/")

@app.route("/encerrar", methods=["POST"])
def encerrar():
    avaliacao = request.form.get("avaliacao")
    if avaliacao in ["sim", "nao"]:
        arquivo_metricas = "metricas_anonimas.json"
        dados = {"ajudou_sim": 0, "ajudou_nao": 0}
        if os.path.exists(arquivo_metricas):
            with open(arquivo_metricas, "r", encoding="utf-8") as f:
                dados = json.load(f)
        if avaliacao == "sim":
            dados["ajudou_sim"] += 1
        else:
            dados["ajudou_nao"] += 1
        with open(arquivo_metricas, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=2)

    encerrar_e_apagar_sessao()
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)