from checkout import subtotal, total_pedido


def test_subtotal():
    assert subtotal([(2, 10.0), (1, 5.0)]) == 25.0


def test_total_sem_cupom():
    assert total_pedido([(1, 30.0)]) == 30.0


def test_total_com_cupom():
    assert total_pedido([(1, 30.0)], cupom=10.0) == 20.0


def test_cupom_maior_que_o_pedido_nao_deixa_total_negativo():
    assert total_pedido([(1, 30.0)], cupom=50.0) == 0.0
