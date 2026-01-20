from produto.produto import Produto
import os


class Estoque:
    def __init__(self):
        self.produtos = []

    # Função para adicionar um produto ao estoque
    def adicionar_produto(self, produto: Produto):
        self.produtos.append(produto)

    # Função para listar todos os produtos no estoque
    def listar_produtos(self):
        print("Produtos no estoque:")
        for produto in self.produtos:
            print(
                f"ID: {produto.get_id()}, "
                f"Nome: {produto.get_nome()}, "
                f"Preço: {produto.get_preco()}"
            )

    # Função para pesquisar um produto por nome
    def pesquisar_produto(self, nome: str):
        for produto in self.produtos:
            if produto.get_nome() == nome:
                return produto
        return None

    # Função para alterar um produto existente
    def alterar_produto(self, nome: str, novo_produto: Produto):
        for i, produto in enumerate(self.produtos):
            if produto.get_nome() == nome:
                self.produtos[i] = novo_produto
                print("Produto alterado com sucesso!")
                return
        print("Produto não encontrado.")

    # Função para remover um produto por nome
    def remover_produto(self, nome: str):
        tamanho_inicial = len(self.produtos)
        self.produtos = [
            produto for produto in self.produtos
            if produto.get_nome() != nome
        ]

        if len(self.produtos) < tamanho_inicial:
            print("Produto removido com sucesso!")
        else:
            print("Produto não encontrado.")

    # Função para exibir um relatório do estoque
    def exibir_relatorio(self):
        total_produtos = len(self.produtos)
        valor_total = sum(produto.get_preco() for produto in self.produtos)

        print("Relatório do Estoque:")
        print(f"Total de Produtos: {total_produtos}")
        print(f"Valor Total: R${valor_total}")

    # Criando o arquivo, caso não exista, e carregando os dados
    def carregar_de_arquivo(self, nome_arquivo: str) -> bool:
        if not os.path.exists(nome_arquivo):
            print(
                "O arquivo não existe ou não pode ser aberto. "
                "Um novo arquivo será criado."
            )
            try:
                open(nome_arquivo, "w", encoding="utf-8").close()
                return True
            except IOError:
                print("Erro ao criar o novo arquivo.")
                return False

        self.produtos.clear()
        dados_lidos = False

        try:
            with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
                for linha in arquivo:
                    linha = linha.strip()
                    if not linha:
                        continue

                    partes = linha.split(",")
                    if len(partes) != 3:
                        continue

                    try:
                        id_produto = int(partes[0])
                        nome = partes[1]
                        preco = float(partes[2])

                        produto = Produto(id_produto, nome, preco)
                        self.produtos.append(produto)
                        dados_lidos = True
                    except ValueError:
                        continue

            if not dados_lidos:
                print("\n\tSem produtos no estoque, adicione algo.")
                return True


        except IOError:
            print("Erro ao abrir o arquivo.")
            return False

        return True

    # Implementação das funções para salvar dados em arquivo
    def salvar_para_arquivo(self, nome_arquivo: str) -> bool:
        try:
            with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
                for produto in self.produtos:
                    arquivo.write(
                        f"{produto.get_id()},"
                        f"{produto.get_nome()},"
                        f"{produto.get_preco()}\n"
                    )
            return True
        except IOError:
            print("Erro ao abrir o arquivo para escrita.")
            return False
