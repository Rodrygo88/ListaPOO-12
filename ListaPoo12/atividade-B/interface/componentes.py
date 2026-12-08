import streamlit as st


def mostrar_registros(registros, converter=None):
    if not registros:
        st.info("Nenhum registro cadastrado.")
        return

    if converter is None:
        linhas = [registro.to_dict() for registro in registros]
    else:
        linhas = [converter(registro) for registro in registros]

    st.dataframe(linhas, use_container_width=True, hide_index=True)


def exibir_vendas(servico, vendas, administrador=False):
    if administrador:
        st.title("Listar as vendas")
    else:
        st.title("Listar minhas compras")

    if not vendas:
        st.info("Nenhuma compra cadastrada.")
        return

    clientes = {cliente.id: cliente for cliente in servico.listar_clientes()}
    linhas = []

    for venda in vendas:
        linha = {
            "Venda": venda.id,
            "Data": venda.data,
            "Total (R$)": f"{venda.total:.2f}",
        }

        if administrador:
            cliente = clientes.get(venda.cliente_id)
            if cliente is None:
                linha["Cliente"] = f"ID {venda.cliente_id}"
                linha["E-mail"] = ""
            else:
                linha["Cliente"] = cliente.nome
                linha["E-mail"] = cliente.email

        linhas.append(linha)

    st.dataframe(linhas, use_container_width=True, hide_index=True)

    vendas_por_id = {venda.id: venda for venda in vendas}
    venda_id = st.selectbox(
        "Venda para visualizar",
        list(vendas_por_id),
        format_func=lambda identificador: (
            f"Venda {identificador} — {vendas_por_id[identificador].data}"
        ),
    )

    produtos = {produto.id: produto for produto in servico.listar_produtos()}
    itens = servico.listar_itens_venda(venda_id)

    if not itens:
        st.info("Esta venda não possui itens cadastrados.")
        return

    linhas_itens = []
    for item in itens:
        produto = produtos.get(item.produto_id)
        if produto is None:
            nome_produto = f"ID {item.produto_id}"
        else:
            nome_produto = produto.nome

        linhas_itens.append({
            "Produto": nome_produto,
            "Quantidade": item.quantidade,
            "Preço unitário (R$)": f"{item.preco_unitario:.2f}",
            "Subtotal (R$)": f"{item.subtotal:.2f}",
        })

    st.subheader("Produtos da venda")
    st.dataframe(linhas_itens, use_container_width=True, hide_index=True)
