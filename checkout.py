def subtotal(itens):
    """itens: lista de tuplas (quantidade, preco_unitario)."""
    return sum(quantidade * preco for quantidade, preco in itens)


def total_pedido(itens, cupom=0.0):
    return max(subtotal(itens) - cupom, 0.0)
