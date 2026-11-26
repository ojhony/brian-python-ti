estoque = [
    {
        "codigo": 101,
        "nome": "Notebook",
        "preco": 3500.0,
        "quantidade": 10,
    },

    {
        "codigo": 102,
        "nome": "Teclado mecânico",
        "preco": 200,
        "quantidade": 42,
    },

    {
        "codigo": 103,
        "nome": "Mouse Gamer Sem Fio Redragon",
        "preco": 90.0,
        "quantidade": 23,
    }
]


#exibir menu
def exibir_menu():
    print('\n===== SISTEMA DE ESTOQUE =====')
    print('1 - Cadastrar produto')
    print('2 - Listar produtos')
    print('3 - Buscar produtos')
    print('4 - Remover produto')
    print('5 - Sair')


#cadastrar
def cadastrar_produto():
    print("\n--- CADASTRAR PRODUTO ---")

    try:
        codigo = int(input('Código do produto: '))

        for produto in estoque:
            if produto['codigo'] == codigo:
                print('Erro! Esse código já está cadastrado.')
                return

        nome = input('Nome do produto: ').strip()

        if nome == "":
            print('Erro! Nome vazio.')
            return

        preco = float(input('Preço do produto: '))

        if preco <= 0:
            print('Erro! O preço não pode ser 0 ou negativo.')
            return

        quantidade = int(input('Quantidade dos produtos: '))

        if quantidade < 0:
            print('Erro! Quantidade não pode ser negativa.')
            return

        produto_novo = {
            'codigo': codigo,
            'nome': nome,
            'preco': preco,
            'quantidade': quantidade,
        }

        estoque.append(produto_novo)

        print('Produto cadastrado com sucesso!')

    except ValueError:
        print('Erro! Digite um valor válido.')


#listar
def listar_produtos():
    print('\n--- LISTA DE PRODUTOS ---')

    if len(estoque) == 0:
        print('Nenhum item cadastrado!')
        return

    for produto in estoque:
        print('-------------------------')
        print(f"Código: {produto['codigo']}")
        print(f"Nome: {produto['nome']}")
        print(f"Preço: R$ {produto['preco']:.2f}")
        print(f"Quantidade: {produto['quantidade']}")


#buscar
def buscar_produto():
    print('\n--- BUSCAR PRODUTO ---')

    try:
        codigo = int(input('Informe o código: '))

        for produto in estoque:
            if produto['codigo'] == codigo:
                print('\nProduto encontrado!')
                print('-------------------------')
                print(f"Código: {produto['codigo']}")
                print(f"Nome: {produto['nome']}")
                print(f"Preço: R$ {produto['preco']:.2f}")
                print(f"Quantidade: {produto['quantidade']}")
                return

        print('Produto não encontrado!')

    except ValueError:
        print('Erro! Digite um código numérico válido.')


#remover
def remover(lista):
    print("\n--- REMOVER PRODUTO ---")

    if len(lista) == 0:
        print("Estoque vazio!")
        return

    try:
        codigo = int(input("Digite o código do produto: "))

        encontrado = False

        for i in range(len(lista)):
            if lista[i]["codigo"] == codigo:

                print("Produto:", lista[i]["nome"])

                confirmacao = input(
                    "Deseja realmente remover? (s/n): "
                ).lower()

                if confirmacao == "s":
                    lista.pop(i)
                    print("Produto removido com sucesso!")
                else:
                    print("Remoção cancelada!")

                encontrado = True
                break

        if encontrado == False:
            print("Produto não encontrado!")

    except ValueError:
        print("Erro: Digite um código numérico válido!")


#menu
while True:

    exibir_menu()

    try:
        menu = int(input('\nEscolha uma das opções: '))

        if menu == 1:
            cadastrar_produto()

        elif menu == 2:
            listar_produtos()

        elif menu == 3:
            buscar_produto()

        elif menu == 4:
            remover(estoque)

        elif menu == 5:
            print('Saindo do sistema...')
            break

        else:
            print('Opção inválida!')

    except ValueError:
        print('Erro! Digite uma opção do menu.')
