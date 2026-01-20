from gerenciador.gerenciador import Gerenciador
from estoque.estoque import Estoque


def main():
    gerenciador = Gerenciador()
    estoque = Estoque()

    # Carrega os dados do arquivo no início do programa
    if not estoque.carregar_de_arquivo("estoque.csv"):
        print("Falha ao carregar dados do arquivo.")
        return

    # Executa o menu principal
    gerenciador.executar()

    # Salva os dados no arquivo ao finalizar o programa
    if not estoque.salvar_para_arquivo("estoque.csv"):
        print("Falha ao salvar dados no arquivo.")
        return


if __name__ == "__main__":
    main()
