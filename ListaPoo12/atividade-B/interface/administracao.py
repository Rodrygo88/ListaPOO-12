import streamlit as st

from servico import Servico

from .componentes import mostrar_registros


class ManterClienteUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Manter clientes")
        clientes = self.servico.listar_clientes()
        mostrar_registros(clientes, lambda cliente: {
            "ID": cliente.id, "Nome": cliente.nome, "E-mail": cliente.email
        })

        with st.expander("Inserir cliente", expanded=not clientes):
            with st.form("inserir_cliente", clear_on_submit=True):
                nome = st.text_input("Nome")
                email = st.text_input("E-mail")
                senha = st.text_input("Senha", type="password")
                enviado = st.form_submit_button("Cadastrar")
            if enviado:
                if not nome.strip() or not email.strip() or not senha:
                    st.error("Preencha o nome, o e-mail e a senha.")
                else:
                    try:
                        self.servico.inserir_cliente(nome.strip(), email.strip(), senha)
                        st.success("Cliente cadastrado.")
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))

        if clientes:
            ids_clientes = [cliente.id for cliente in clientes]
            clientes_por_id = {cliente.id: cliente for cliente in clientes}
            with st.expander("Atualizar cliente"):
                id_cliente = st.selectbox(
                    "Cliente",
                    ids_clientes,
                    format_func=lambda identificador: (
                        f"{identificador} - {clientes_por_id[identificador].nome}"
                    ),
                    key="cliente_atualizar",
                )
                cliente = clientes_por_id[id_cliente]
                with st.form("atualizar_cliente"):
                    nome = st.text_input("Nome", value=cliente.nome)
                    email = st.text_input("E-mail", value=cliente.email)
                    enviado = st.form_submit_button("Salvar alterações")
                if enviado:
                    if not nome.strip() or not email.strip():
                        st.error("Preencha o nome e o e-mail.")
                    else:
                        try:
                            atualizado = self.servico.atualizar_cliente(
                                id_cliente,
                                nome.strip(),
                                email.strip(),
                            )
                            if atualizado:
                                st.success("Cliente atualizado.")
                                st.rerun()
                            else:
                                st.error("Cliente não encontrado.")
                        except ValueError as erro:
                            st.error(str(erro))

            with st.expander("Excluir cliente"):
                id_cliente = st.selectbox(
                    "Cliente para excluir",
                    ids_clientes,
                    format_func=lambda identificador: (
                        f"{identificador} - {clientes_por_id[identificador].nome}"
                    ),
                    key="cliente_excluir",
                )
                if st.button("Excluir cliente", type="secondary"):
                    try:
                        if self.servico.excluir_cliente(id_cliente):
                            st.success("Cliente excluído.")
                            st.rerun()
                        else:
                            st.error("Cliente não encontrado.")
                    except ValueError as erro:
                        st.error(str(erro))


class ManterCategoriaUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Manter categorias")
        categorias = self.servico.listar_categorias()
        mostrar_registros(categorias)

        with st.expander("Inserir categoria", expanded=not categorias):
            with st.form("inserir_categoria", clear_on_submit=True):
                nome = st.text_input("Nome da categoria")
                enviado = st.form_submit_button("Cadastrar")
            if enviado:
                if not nome.strip():
                    st.error("Informe o nome da categoria.")
                else:
                    try:
                        self.servico.inserir_categoria(nome.strip())
                        st.success("Categoria cadastrada.")
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))

        if categorias:
            ids_categorias = [categoria.id for categoria in categorias]
            categorias_por_id = {categoria.id: categoria for categoria in categorias}
            with st.expander("Atualizar categoria"):
                id_categoria = st.selectbox(
                    "Categoria",
                    ids_categorias,
                    format_func=lambda identificador: (
                        f"{identificador} - {categorias_por_id[identificador].nome}"
                    ),
                    key="categoria_atualizar",
                )
                with st.form("atualizar_categoria"):
                    nome = st.text_input("Nome", value=categorias_por_id[id_categoria].nome)
                    enviado = st.form_submit_button("Salvar alterações")
                if enviado:
                    if not nome.strip():
                        st.error("Informe o nome da categoria.")
                    else:
                        try:
                            if self.servico.atualizar_categoria(id_categoria, nome.strip()):
                                st.success("Categoria atualizada.")
                                st.rerun()
                            else:
                                st.error("Categoria não encontrada.")
                        except ValueError as erro:
                            st.error(str(erro))

            with st.expander("Excluir categoria"):
                id_categoria = st.selectbox(
                    "Categoria para excluir",
                    ids_categorias,
                    format_func=lambda identificador: (
                        f"{identificador} - {categorias_por_id[identificador].nome}"
                    ),
                    key="categoria_excluir",
                )
                if st.button("Excluir categoria", type="secondary"):
                    try:
                        if self.servico.excluir_categoria(id_categoria):
                            st.success("Categoria excluída.")
                            st.rerun()
                        else:
                            st.error("Categoria não encontrada.")
                    except ValueError as erro:
                        st.error(str(erro))


class ManterProdutoUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Manter produtos")
        produtos = self.servico.listar_produtos()
        categorias = self.servico.listar_categorias()
        nomes_categoria = {categoria.id: categoria.nome for categoria in categorias}
        mostrar_registros(produtos, lambda produto: {
            "ID": produto.id,
            "Nome": produto.nome,
            "Preço (R$)": f"{produto.preco:.2f}",
            "Estoque": produto.estoque,
            "Categoria": nomes_categoria.get(produto.categoria_id, f"ID {produto.categoria_id}"),
        })

        if not categorias:
            st.info("Cadastre uma categoria antes de inserir produtos.")
            return

        categoria_ids = [categoria.id for categoria in categorias]
        categoria_label = lambda categoria_id: nomes_categoria[categoria_id]
        with st.expander("Inserir produto", expanded=not produtos):
            with st.form("inserir_produto", clear_on_submit=True):
                nome = st.text_input("Nome do produto")
                preco = st.number_input(
                    "Preço (R$)", min_value=0.0, step=0.5, format="%.2f"
                )
                estoque = st.number_input(
                    "Estoque inicial", min_value=0, step=1
                )
                categoria_id = st.selectbox(
                    "Categoria",
                    categoria_ids,
                    format_func=categoria_label,
                )
                enviado = st.form_submit_button("Cadastrar")
            if enviado:
                if not nome.strip():
                    st.error("Informe o nome do produto.")
                else:
                    try:
                        self.servico.inserir_produto(
                            nome.strip(),
                            preco,
                            int(estoque),
                            categoria_id,
                        )
                        st.success("Produto cadastrado.")
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))

        if produtos:
            ids_produtos = [produto.id for produto in produtos]
            produtos_por_id = {produto.id: produto for produto in produtos}
            with st.expander("Atualizar produto"):
                id_produto = st.selectbox(
                    "Produto",
                    ids_produtos,
                    format_func=lambda identificador: (
                        f"{identificador} - {produtos_por_id[identificador].nome}"
                    ),
                    key="produto_atualizar",
                )
                produto = produtos_por_id[id_produto]
                with st.form("atualizar_produto"):
                    nome = st.text_input("Nome", value=produto.nome)
                    preco = st.number_input(
                        "Preço (R$)",
                        min_value=0.0,
                        value=float(produto.preco),
                        step=0.5,
                        format="%.2f",
                    )
                    estoque = st.number_input(
                        "Estoque",
                        min_value=0,
                        value=int(produto.estoque),
                        step=1,
                    )
                    if produto.categoria_id in categoria_ids:
                        indice = categoria_ids.index(produto.categoria_id)
                    else:
                        indice = 0
                    categoria_id = st.selectbox(
                        "Categoria",
                        categoria_ids,
                        index=indice,
                        format_func=categoria_label,
                        key="produto_categoria_editar",
                    )
                    enviado = st.form_submit_button("Salvar alterações")
                if enviado:
                    if not nome.strip():
                        st.error("Informe o nome do produto.")
                    else:
                        try:
                            atualizado = self.servico.atualizar_produto(
                                id_produto,
                                nome.strip(),
                                preco,
                                int(estoque),
                                categoria_id,
                            )
                            if atualizado:
                                st.success("Produto atualizado.")
                                st.rerun()
                            else:
                                st.error("Produto não encontrado.")
                        except ValueError as erro:
                            st.error(str(erro))

            with st.expander("Excluir produto"):
                id_produto = st.selectbox(
                    "Produto para excluir",
                    ids_produtos,
                    format_func=lambda identificador: (
                        f"{identificador} - {produtos_por_id[identificador].nome}"
                    ),
                    key="produto_excluir",
                )
                if st.button("Excluir produto", type="secondary"):
                    try:
                        if self.servico.excluir_produto(id_produto):
                            st.success("Produto excluído.")
                            st.rerun()
                        else:
                            st.error("Produto não encontrado.")
                    except ValueError as erro:
                        st.error(str(erro))


class ReajustarProdutoUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Reajustar preços dos produtos")
        produtos = self.servico.listar_produtos()
        if not produtos:
            st.info("Não há produtos cadastrados para reajustar.")
            return

        percentual = st.number_input(
            "Percentual (negativo para promoção)",
            value=0.0,
            step=1.0,
            help="Por exemplo, 10 aumenta os preços em 10%; -5 reduz em 5%.",
        )
        st.caption(f"Prévia: os preços serão multiplicados por {1 + percentual / 100:.4f}.")
        if st.button("Aplicar reajuste", type="primary"):
            try:
                atualizados = self.servico.reajustar_produtos(percentual)
                st.success(f"Reajuste aplicado a {len(atualizados)} produto(s).")
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))

        st.subheader("Preços atuais")
        mostrar_registros(produtos, lambda p: {
            "ID": p.id, "Produto": p.nome, "Preço (R$)": f"{p.preco:.2f}"
        })
