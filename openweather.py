import os
import requests
from pprint import pprint
import dotenv
import streamlit as st

def fazer_request(url, params=None):
    resposta = requests.get(url, params=params)

    try:
        resposta.raise_for_status()
    except requests.HTTPError as e:
        print(f"Erro no request: {e}")
        resultado = None

    else:
        resultado = resposta.json()

    return resultado

def pegar_tempo_para_local(local):
    dotenv.load_dotenv()
    token = os.environ["CHAVE_API"]

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "appid" : token,
        "q" : local,
        "units" : "metric",
        "lang" : "pt_br"
    }

    dados_tempo = fazer_request(url=url, params=params)

    return dados_tempo

def main():
    st.title("Web App de Tempo")
    st.write("Dados do OpenWeather")

    local = st.text_input("Busque por uma cidade: ")

    dados_tempo = pegar_tempo_para_local(local=local)

    if not dados_tempo:
        st.warning(f"Dados não encontrados para {local}")
        st.stop()

    clima_atual = dados_tempo["weather"][0]["description"]
    temperatura = dados_tempo["main"]["temp"]

    st.metric(label="Temperatura", value=f"{temperatura}°C")

    st.metric(label="Tempo atual", value=clima_atual.upper())

if __name__ == "__main__":
    import sys
    from streamlit.runtime import exists

    if exists():
        main()
    else:
        from streamlit.web import cli
        sys.argv = ["streamlit", "run", __file__]
        sys.exit(cli.main())