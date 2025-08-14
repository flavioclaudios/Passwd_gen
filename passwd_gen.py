import streamlit as st
import random
import string

# Configuração da página
st.set_page_config(page_title="Gerador de Senhas", page_icon="🔐")

st.title("🔐 Gerador de Senhas Seguras")

# Parâmetros do usuário
tamanho = st.slider("Escolha o tamanho da senha:", min_value=6, max_value=32, value=12)
usar_letras = st.checkbox("Incluir letras (A-Z, a-z)", value=True)
usar_numeros = st.checkbox("Incluir números (0-9)", value=True)
usar_simbolos = st.checkbox("Incluir símbolos (!@#$...)", value=True)

# Função para gerar senha
def gerar_senha(tamanho, letras, numeros, simbolos):
    caracteres = ""
    if letras:
        caracteres += string.ascii_letters
    if numeros:
        caracteres += string.digits
    if simbolos:
        caracteres += string.punctuation

    if not caracteres:
        return "Selecione pelo menos um tipo de caractere."

    return ''.join(random.choice(caracteres) for _ in range(tamanho))

# Botão de geração
if st.button("Gerar Senha"):
    senha = gerar_senha(tamanho, usar_letras, usar_numeros, usar_simbolos)
    st.code(senha, language='text')

