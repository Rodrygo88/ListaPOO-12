import streamlit as st

from servico import Servico

from .administracao import (
    ManterCategoriaUI,
    ManterClienteUI,
    ManterProdutoUI,
    ReajustarProdutoUI,
)
from .componentes import exibir_vendas
from .loja import CarrinhoUI, ListarProdutosUI


class AplicacaoUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def main(self):
        st.set_page_config(
            page_title="Comércio Eletrônico",
            page_icon="🛒",
            layout="wide",
        )
        st.sidebar.title("Sistema de comércio")

        cliente_id = st.session_state.get("cliente_id")
        cliente = self.servico.listar_id_cliente(cliente_id) if cliente_id else None

        if cliente is None:
            self._exibir_acesso(cliente_id)
            return

        administrador = cliente.email.casefold() == "admin"
        tipo_cliente = "Admin" if administrador else "Cliente"
        st.sidebar.write(f"{cliente.nome} ({tipo_cliente})")

        if st.sidebar.button("Sair do sistema"):
            self.servico.registrar_carrinho(cliente.id, {})
            st.session_state.pop("cliente_id", None)
            st.session_state.pop("carrinho", None)
            st.rerun()

        if administrador:
            paginas = {
                "Manter clientes": "clientes",
                "Manter categorias": "categorias",
                "Manter produtos": "produtos",
                "Reajustar preços": "reajuste",
                "Listar as vendas": "vendas",
            }
        else:
            st.session_state.setdefault("carrinho", {})
            self.servico.registrar_carrinho(
                cliente.id,
                st.session_state["carrinho"],
            )
            paginas = {
                "Listar produtos": "produtos_loja",
                "Visualizar o carrinho": "carrinho",
                "Listar minhas compras": "compras",
            }

        destino = st.sidebar.radio("Menu", list(paginas))
        self._exibir_pagina(paginas[destino], cliente)

    def _exibir_acesso(self, cliente_id):
        if cliente_id:
            self.servico.registrar_carrinho(cliente_id, {})

        st.session_state.pop("cliente_id", None)
        st.session_state.pop("carrinho", None)

        paginas = {
            "Entrar no sistema": "entrar",
            "Abrir conta": "conta",
        }
        destino = st.sidebar.radio("Menu", list(paginas))

        if paginas[destino] == "entrar":
            self._entrar()
        else:
            self._abrir_conta()

    def _exibir_pagina(self, destino, cliente):
        if destino == "clientes":
            ManterClienteUI(self.servico).exibir()
        elif destino == "categorias":
            ManterCategoriaUI(self.servico).exibir()
        elif destino == "produtos":
            ManterProdutoUI(self.servico).exibir()
        elif destino == "reajuste":
            ReajustarProdutoUI(self.servico).exibir()
        elif destino == "vendas":
            vendas = self.servico.listar_vendas()
            exibir_vendas(self.servico, vendas, administrador=True)
        elif destino == "produtos_loja":
            ListarProdutosUI(self.servico).exibir()
        elif destino == "carrinho":
            CarrinhoUI(self.servico).exibir(cliente)
        else:
            vendas = self.servico.listar_compras_cliente(cliente.id)
            exibir_vendas(self.servico, vendas)

    def _entrar(self):
        st.title("Entrar no sistema")

        with st.form("entrar"):
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")
            enviado = st.form_submit_button("Entrar")

        if enviado:
            cliente = self.servico.autenticar(email, senha)
            if cliente is None:
                st.error("E-mail ou senha inválidos.")
            else:
                st.session_state["cliente_id"] = cliente.id
                st.rerun()

    def _abrir_conta(self):
        st.title("Abrir conta")

        with st.form("abrir_conta"):
            nome = st.text_input("Nome")
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")
            enviado = st.form_submit_button("Cadastrar")

        if not enviado:
            return

        if not nome.strip() or not email.strip() or not senha:
            st.error("Preencha o nome, o e-mail e a senha.")
            return

        try:
            self.servico.inserir_cliente(nome.strip(), email.strip(), senha)
            st.success("Conta cadastrada. Entre no sistema para continuar.")
        except ValueError as erro:
            st.error(str(erro))
