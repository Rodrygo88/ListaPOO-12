import streamlit as st

from servico import Servico

from .componentes import mostrar_registros


class ListarProdutosUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Listar produtos")
        produtos = self.servico.listar_produtos()
        categorias = {
            categoria.id: categoria.nome
            for categoria in self.servico.listar_categorias()
        }
        mostrar_registros(produtos, lambda produto: {
            "ID": produto.id,
            "Nome": produto.nome,
            "Preço (R$)": f"{produto.preco:.2f}",
            "Estoque": produto.estoque,
            "Categoria": categorias.get(
                produto.categoria_id,
                f"ID {produto.categoria_id}",
            ),
        })

        disponiveis = [produto for produto in produtos if produto.estoque > 0]
        if not disponiveis:
            st.info("Não há produtos disponíveis para adicionar ao carrinho.")
            return

        produtos_por_id = {produto.id: produto for produto in disponiveis}
        produto_id = st.selectbox(
            "Produto",
            list(produtos_por_id),
            format_func=lambda identificador: (
                f"{produtos_por_id[identificador].nome} — "
                f"R$ {produtos_por_id[identificador].preco:.2f}"
            ),
        )
        produto = produtos_por_id[produto_id]
        quantidade = st.number_input(
            "Quantidade",
            min_value=1,
            max_value=int(produto.estoque),
            value=1,
            step=1,
        )
        if st.button("Inserir produto no carrinho"):
            carrinho = st.session_state.setdefault("carrinho", {})
            nova_quantidade = carrinho.get(produto_id, 0) + int(quantidade)
            if nova_quantidade > produto.estoque:
                st.error("A quantidade ultrapassa o estoque disponível.")
            else:
                carrinho[produto_id] = nova_quantidade
                self.servico.registrar_carrinho(
                    st.session_state["cliente_id"], carrinho)
                st.success(f"{produto.nome} adicionado ao carrinho.")


class CarrinhoUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self, cliente):
        st.title("Visualizar o carrinho")
        carrinho = st.session_state.setdefault("carrinho", {})
        if not carrinho:
            st.info("O carrinho está vazio.")
            return

        produtos = {produto.id: produto for produto in self.servico.listar_produtos()}
        linhas = []
        total = 0.0
        for produto_id, quantidade in carrinho.items():
            produto = produtos.get(produto_id)
            if produto is None:
                linhas.append({
                    "Produto": f"ID {produto_id} (não encontrado)",
                    "Quantidade": quantidade,
                })
                continue
            subtotal = produto.preco * quantidade
            total += subtotal
            linhas.append({
                "Produto": produto.nome,
                "Preço unitário (R$)": f"{produto.preco:.2f}",
                "Quantidade": quantidade,
                "Subtotal (R$)": f"{subtotal:.2f}",
            })
        st.dataframe(linhas, use_container_width=True, hide_index=True)
        st.subheader(f"Total: R$ {total:.2f}")
        if st.button("Comprar o carrinho", type="primary"):
            try:
                venda = self.servico.comprar_carrinho(cliente.id, carrinho)
                carrinho.clear()
                self.servico.registrar_carrinho(cliente.id, carrinho)
                st.success(f"Compra confirmada. Número da venda: {venda.id}.")
            except ValueError as erro:
                st.error(str(erro))
