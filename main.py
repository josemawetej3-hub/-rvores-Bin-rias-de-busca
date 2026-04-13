class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

class ArvoreBinaria:
    def __init__(self):
        self.raiz = None
    def inserir(self, valor):
        if self.raiz is None:
            self.raiz = No(valor)
        else:
            self._inserir_recursivo(valor, self.raiz)
    def _inserir_recursivo(self, valor, no_atual):
        if valor < no_atual.valor:
            if no_atual.esquerda is None:
                no_atual.esquerda = No(valor)
            else:
                self._inserir_recursivo(valor, no_atual.esquerda)
        else:
            if no_atual.direita is None:
                no_atual.direita = No(valor)
            else:
                self._inserir_recursivo(valor, no_atual.direita)

    def remover(self, valor):
        self.raiz = self._remover_recursivo(self.raiz, valor)

    def _remover_recursivo(self, no, valor):
        if no is None:
            return no
        if valor < no.valor:
            no.esquerda = self._remover_recursivo(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._remover_recursivo(no.direita, valor)
        else:

            if no.esquerda is None:
                return no.direita
            elif no.direita is None:
                return no.esquerda

            sucessor = self._min_valor_no(no.direita)
            no.valor = sucessor.valor
            # Remover o sucessor
            no.direita = self._remover_recursivo(no.direita, sucessor.valor)

        return no

    def _min_valor_no(self, no):
        atual = no
        while atual.esquerda is not None:
            atual = atual.esquerda
        return atual

    def percurso_pre_ordem(self, no):
        if no:
            print(f'{no.valor} ', end='')
            self.percurso_pre_ordem(no.esquerda)
            self.percurso_pre_ordem(no.direita)

    def percurso_em_ordem(self, no):
        if no:
            self.percurso_em_ordem(no.esquerda)
            print(f'{no.valor} ', end='')
            self.percurso_em_ordem(no.direita)

    def percurso_pos_ordem(self, no):
        if no:
            self.percurso_pos_ordem(no.esquerda)
            self.percurso_pos_ordem(no.direita)
            print(f'{no.valor} ', end='')
def menu():
    arvore = ArvoreBinaria()

    while True:
        print("\n" + "=" * 15)
        print(" ÁRVORE BINÁRIA")
        print("=" * 15)
        print("1. Inserir um número")
        print("2. Remover um número")
        print("3. Ver em Pré-ordem")
        print("4. Ver em Em-ordem (Ordenada)")
        print("5. Ver em Pós-ordem")
        print("6. Sair do programa")

        opcao = input("\nEscolha uma opção: ")

        if opcao == '1':
            try:
                num = int(input("Digite o número para inserir: "))
                arvore.inserir(num)
                print(f"Sucesso: {num} foi adicionado!")
            except ValueError:
                print("Erro: Digite apenas números inteiros.")

        elif opcao == '2':
            try:
                num = int(input("Digite o número para remover: "))
                arvore.remover(num)
                print(f"Pedido de remoção de {num} processado.")
            except ValueError:
                print("Erro: Digite apenas números inteiros.")

        elif opcao in ['3', '4', '5']:
            if arvore.raiz is None:
                print("\nA árvore está vazia!")
            else:
                print("\nResultado:")
                if opcao == '3':
                    arvore.percurso_pre_ordem(arvore.raiz)
                elif opcao == '4':
                    arvore.percurso_em_ordem(arvore.raiz)
                elif opcao == '5':
                    arvore.percurso_pos_ordem(arvore.raiz)
                print()

        elif opcao == '6':
            print("A encerrar o programa...")
            break
        else:
            print("Opção inválida!")


if __name__ == "__main__":
    menu()