import os
from flask import Flask, render_template, request

app = Flask(__name__)

# --- TAREFA 1: Lendo do Ambiente (que o RENDER vai nos dar) ---
FUNIL_CONSULTAS_ID = os.getenv("CONSULTAS_PANEL_ID", "consultas_default")
FUNIL_CIRURGIAS_ID = os.getenv("CIRURGIAS_PANEL_ID", "cirurgias_default")

# Dados Falsos (Mock)
DADOS_MOCK = {
    # Usamos os IDs lidos do ENV como chaves!
    FUNIL_CONSULTAS_ID: {
        "titulo_funil": "Funil de Consultas (Lido do Render)",
        "leads": 150,
        "conversoes": 30,
        "win_rate": 20.0,
    },
    FUNIL_CIRURGIAS_ID: {
        "titulo_funil": "Funil de Cirurgias (Lido do Render)",
        "leads": 40,
        "conversoes": 15,
        "win_rate": 37.5,
    },
}


@app.route("/dashboard")
def dashboard_route():
    # --- TAREFA 2: Seletor de Funil ---
    funil_selecionado = request.args.get("funil", default=FUNIL_CONSULTAS_ID)

    dados_para_exibir = DADOS_MOCK.get(funil_selecionado, {})

    return render_template(
        "dashboard.html",
        dados=dados_para_exibir,
        funil_atual=funil_selecionado,
        # Vamos passar os IDs para o template para o <option>
        id_consultas=FUNIL_CONSULTAS_ID,
        id_cirurgias=FUNIL_CIRURGIAS_ID,
    )


if __name__ == "__main__":
    # Esta parte é ignorada pelo Render, mas boa para testes locais
    app.run()
