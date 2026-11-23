estoque = [
    {
       "codigo": 101,
       "nome": "Notebook",
       "preco": 3500.0,
       'quantidade': 10,
    },

    {
        'codigo': 102,
        'nome': 'Teclado mecânico',
        'preco': 200,
        'quantidade': 42,
    },

    {
        'codigo': 103,
        'nome': 'Mouse Gamer Sem Fio Redragon',
        'preco': 90.0,
        'quantidade': 23,
    }

]

def exibir_menu():
    print('\n===== SISTEMA DE ESTOQUE =====')
    print('1 - Cadastrar produto')
    print('2 - Listar produtos')
    print('3 - Buscar produtos')
    print('4 - Remover produto')
    print('5 - Sair')

def cadastrar_produto():
    print("\n--- CADASTRAR PRODUTO ---")
    try:
        codigo = int(input('Código do produto: '))

        for produto in lista:
            if produto['codigo'] == codigo:
                print('Erro! esse código já está cadastrado')
                return
        
        nome = input('Nome do produto:').strip()

        if nome == "":
            print('Erro! nome vazio')
            return
        
        preco = float(input('Preço do produto: '))

        if preco <= 0:
            print('Erro! o produto não pode ser 0 ou negativo')
            return
        
        quantidade = int(input('Quantidade dos produtos: '))
        
        if quantidade < 0:
            print('Erro!  quantidade não pode ser negativa')
            return

        produto_novo = [
            {
                'codigo': codigo,
                'nome': nome,
                'preco': preco,
                'quantidade': quantidade,
            }
        ]

        estoque.append(novo_produto)

        print('Produto cadastrado com sucesso!')

    except ValueError:
        print('Erro! digite um valor válido')


def listar_produtos():
    print('\n--- LISTA DE PRODUTOS ---')

    if len(estoque) == 0:
        print('Nenhum item cadastrado!')
        return

    for produto in estoque:
        print('-------------------------')
        print(f'Código: {produto['codigo']}')
        print(f'Nome: {produto['nome']}')
        print(f'Preço: {produto['preco']}')
        print(f'Quantidade {produto['quantidade']}')
        return