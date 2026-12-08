from datetime import date, datetime
from math import isfinite


class Modelo:
    campos = ()

    @staticmethod
    def validar_texto(valor, descricao, aparar=True):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"{descricao} não pode ficar vazio.")
        return valor.strip() if aparar else valor

    @staticmethod
    def validar_valor_nao_negativo(valor, descricao):
        try:
            valor = float(valor)
        except (TypeError, ValueError):
            raise ValueError(f"{descricao} deve ser numérico.") from None
        if not isfinite(valor) or valor < 0:
            raise ValueError(f"{descricao} não pode ser negativo.")
        return valor

    def para_dicionario(self):
        return {campo: getattr(self, campo) for campo in self.campos}

    @classmethod
    def de_dicionario(cls, dados):
        return cls(**dados)

    to_dict = para_dicionario
    from_dict = de_dicionario


class Cliente(Modelo):
    campos = ("id", "nome", "email", "senha")

    def __init__(self, id, nome, email, senha=""):
        self.__id = id
        self.nome = nome
        self.email = email
        self.senha = senha

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        self.__nome = self.validar_texto(valor, "Nome do cliente")

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, valor):
        self.__email = self.validar_texto(valor, "E-mail")

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, valor):
        self.__senha = self.validar_texto(valor, "Senha", aparar=False)

    def __str__(self):
        return f"{self.id} - {self.nome} ({self.email})"


class Categoria(Modelo):
    campos = ("id", "nome")

    def __init__(self, id, nome):
        self.__id = id
        self.nome = nome

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        self.__nome = self.validar_texto(valor, "Descrição da categoria")

    def __str__(self):
        return f"{self.id} - {self.nome}"


class Produto(Modelo):
    campos = ("id", "nome", "preco", "estoque", "categoria_id")

    def __init__(self, id, nome, preco, estoque, categoria_id):
        self.__id = id
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
        self.categoria_id = categoria_id

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        self.__nome = self.validar_texto(valor, "Descrição do produto")

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, valor):
        self.__preco = self.validar_valor_nao_negativo(valor, "Preço")

    @property
    def estoque(self):
        return self.__estoque

    @estoque.setter
    def estoque(self, valor):
        if isinstance(valor, bool):
            raise ValueError("Estoque deve ser um número inteiro não negativo.")
        try:
            inteiro = int(valor)
        except (TypeError, ValueError):
            raise ValueError("Estoque deve ser um número inteiro não negativo.") from None
        if inteiro != valor or inteiro < 0:
            raise ValueError("Estoque deve ser um número inteiro não negativo.")
        self.__estoque = inteiro

    @property
    def categoria_id(self):
        return self.__categoria_id

    @categoria_id.setter
    def categoria_id(self, valor):
        self.__categoria_id = valor

    def __str__(self):
        return (f"{self.id} - {self.nome} | R$ {self.preco:.2f} | "
                f"Estoque: {self.estoque} | Categoria: {self.categoria_id}")


class Venda(Modelo):
    campos = ("id", "cliente_id", "data", "total")

    def __init__(self, id, cliente_id, data, total=0.0):
        self.__id = id
        self.cliente_id = cliente_id
        self.data = data
        self.total = total

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def cliente_id(self):
        return self.__cliente_id

    @cliente_id.setter
    def cliente_id(self, valor):
        self.__cliente_id = valor

    @property
    def data(self):
        return self.__data

    @data.setter
    def data(self, valor):
        try:
            if isinstance(valor, datetime):
                data_venda = valor
                texto = valor.strftime("%d/%m/%Y %H:%M")
            elif isinstance(valor, date):
                data_venda = datetime.combine(valor, datetime.min.time())
                texto = data_venda.strftime("%d/%m/%Y %H:%M")
            else:
                data_venda = datetime.strptime(valor, "%d/%m/%Y %H:%M")
                texto = valor
        except (TypeError, ValueError):
            raise ValueError("Data da venda inválida.") from None
        if data_venda > datetime.now():
            raise ValueError("A data da venda não pode estar no futuro.")
        self.__data = texto

    @property
    def total(self):
        return self.__total

    @total.setter
    def total(self, valor):
        self.__total = valor

    def __str__(self):
        return f"Venda {self.id} | Cliente: {self.cliente_id} | {self.data} | R$ {self.total:.2f}"


class VendaItem(Modelo):
    campos = ("id", "venda_id", "produto_id", "quantidade", "preco_unitario")

    def __init__(self, id, venda_id, produto_id, quantidade, preco_unitario):
        self.__id = id
        self.venda_id = venda_id
        self.produto_id = produto_id
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def venda_id(self):
        return self.__venda_id

    @venda_id.setter
    def venda_id(self, valor):
        self.__venda_id = valor

    @property
    def produto_id(self):
        return self.__produto_id

    @produto_id.setter
    def produto_id(self, valor):
        self.__produto_id = valor

    @property
    def quantidade(self):
        return self.__quantidade

    @quantidade.setter
    def quantidade(self, valor):
        if isinstance(valor, bool):
            raise ValueError("Quantidade não pode ser negativa.")
        try:
            quantidade = int(valor)
        except (TypeError, ValueError):
            raise ValueError("Quantidade deve ser um número inteiro não negativo.") from None
        if quantidade != valor or quantidade < 0:
            raise ValueError("Quantidade não pode ser negativa.")
        self.__quantidade = quantidade

    @property
    def preco_unitario(self):
        return self.__preco_unitario

    @preco_unitario.setter
    def preco_unitario(self, valor):
        self.__preco_unitario = self.validar_valor_nao_negativo(valor, "Preço unitário")

    @property
    def subtotal(self):
        return self.quantidade * self.preco_unitario

    def __str__(self):
        return (f"Item {self.id} | Venda: {self.venda_id} | Produto: {self.produto_id} | "
                f"Quantidade: {self.quantidade} | Subtotal: R$ {self.subtotal:.2f}")
