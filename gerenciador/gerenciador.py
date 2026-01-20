from estoque.estoque import Estoque
from produto.produto import Produto


class Gerenciador:

    # Funções utilitárias
    def ler_string(self, mensagem: str) -> str:
        return input(mensagem)

    def ler_inteiro(self, mensagem: str) -> int:
        while True:
            try:
                return int(input(mensagem))
            except ValueError:
                print("Entrada inválida. Digite um número inteiro.")

    def ler_double(self, mensagem: str) -> float:
        while True:
            try:
                return float(input(mensagem))
            except ValueError:
                print("Entrada inválida. Digite um número válido.")

    # Funções de interação do usuário
    def adicionar_produto(self, estoque: Estoque):
        id_produto = self.ler_inteiro("Digite o ID do produto: ")
        nome = self.ler_string("Digite o nome do produto: ")
        preco = self.ler_double("Digite o preço do produto: ")

        novo_produto = Produto(id_produto, nome, preco)
        estoque.adicionar_produto(novo_produto)
        print("Produto adicionado com sucesso!")

    def listar_produtos(self, estoque: Estoque):
        estoque.listar_produtos()

    def pesquisar_exibir_produto(self, estoque: Estoque):
        nome = self.ler_string("Digite o nome do produto a ser pesquisado: ")
        produto = estoque.pesquisar_produto(nome)

        if produto:
            print("Produto encontrado:")
            print(
                f"ID: {produto.get_id()}, "
                f"Nome: {produto.get_nome()}, "
                f"Preco: {produto.get_preco()}"
            )
        else:
            print("Produto nao encontrado.")

    def alterar_produto(self, estoque: Estoque):
        nome = self.ler_string("Digite o nome do produto a ser alterado: ")
        produto = estoque.pesquisar_produto(nome)

        if produto:
            id_produto = produto.get_id()
            novo_nome = self.ler_string("Digite o novo nome do produto: ")
            novo_preco = self.ler_double("Digite o novo preço do produto: ")

            novo_produto = Produto(id_produto, novo_nome, novo_preco)
            estoque.alterar_produto(nome, novo_produto)
        else:
            print("Produto nao encontrado.")

    def remover_produto(self, estoque: Estoque):
        nome = self.ler_string("Digite o nome do produto a ser removido: ")
        estoque.remover_produto(nome)

    def exibir_relatorio_estoque(self, estoque: Estoque):
        print("Relatório do Estoque:")
        estoque.listar_produtos()

    # Loop principal
    def executar(self):
        estoque = Estoque()

        while True:
            print("\nMenu:")
            print("1. Adicionar Produto")
            print("2. Listar Produtos")
            print("3. Pesquisar e Exibir Produto")
            print("4. Alterar Produto")
            print("5. Remover Produto")
            print("6. Exibir Relatorio de Estoque")
            print("7. Sair")

            opcao = self.ler_inteiro("Escolha uma opcao: ")

            if opcao == 1:
                self.adicionar_produto(estoque)
            elif opcao == 2:
                self.listar_produtos(estoque)
            elif opcao == 3:
                self.pesquisar_exibir_produto(estoque)
            elif opcao == 4:
                self.alterar_produto(estoque)
            elif opcao == 5:
                self.remover_produto(estoque)
            elif opcao == 6:
                self.exibir_relatorio_estoque(estoque)
            elif opcao == 7:
                print("Saindo do programa...")
                break
            else:
                print("Opcao invalida!")
