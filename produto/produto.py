class Produto:
    def __init__(self, id: int, nome: str, preco: float):
        self._id = id
        self._nome = nome
        self._preco = preco

    def get_id(self) -> int:
        return self._id

    def get_nome(self) -> str:
        return self._nome

    def get_preco(self) -> float:
        return self._preco
