
import json

materiais = []
def salvar_materiais():
    with open('estoque.json', 'w', encoding='utf-8') as arquivo:
        json.dump(materiais, arquivo, ensure_ascii=False, indent=4)


def cadastrar_material():
    print('\n--- CADASTRO DE MATERIAL ---')

    codigo = input('Código do material: ')

    for material in materiais:
        if material['codigo'] == codigo:
            print('Já existe um material cadastrado com esse código!')
            return

    nome = input('Nome do material: ')
    try:
        quantidade = int(input('Quantidade inicial: '))
    except ValueError:
        print('Digite apenas números inteiros!')
        return
    if quantidade < 0:
        print('A quantidade não pode ser negativa!')
        return

    try:
        estoque_minimo = int(input('Estoque mínimo: '))
    except ValueError:
        print('Digite apenas números inteiros!')
        return

    if estoque_minimo < 0:
        print('O estoque mínimo não pode ser negativo!')
        return

    material = {
        'codigo': codigo,
        'nome': nome,
        'quantidade': quantidade,
        'estoque_minimo': estoque_minimo
    }

    materiais.append(material)
    salvar_materiais()
    print('\nMaterial cadastrado com sucesso!')


def menu():
    while True:
        print('\n==========================')
        print('   SISTEMA DE CONTROLE DE ESTOQUE')
        print('               GRÁFICA')
        print('==========================')
        print('1 - Cadastrar material')
        print('2 - Consultar materiais')
        print('3 - Registrar entrada')
        print('4 - Registrar saída')
        print('5 - Sair')

        opcao = input('\nEscolha uma opção: ')

        if opcao == '1':
            cadastrar_material()
        elif opcao == '2':
            consultar_materiais()
        elif opcao == '3':
            registrar_entrada()
        elif opcao == '4':
            registrar_saida()
        elif opcao == '5':
            print('Saindo do sistema')
            break
        else:
            print('Opção inválida!')


def consultar_materiais():
    print('\n--- ESTOQUE DE MATERIAIS ---')

    if len(materiais) == 0:
        print('Nenhum material cadastrado.')
        return

    for material in materiais:
        print('---------------------------')
        print('Código:', material['codigo'])
        print('Nome:', material['nome'])
        print('Quantidade:', material['quantidade'])
        print('Estoque mínimo:', material['estoque_minimo'])

        if material['quantidade'] <= material['estoque_minimo']:
            print('ATENÇÃO: ESTOQUE BAIXO!')


def registrar_entrada():
    print('\n--- REGISTRAR ENTRADA ---')

    codigo = input('Digite o código do material: ')

    for material in materiais:
        if material['codigo'] == codigo:
            print('Material encontrado!')

            try:
                quantidade = int(input('Quantidade recebida: '))
            except ValueError:
                print('Digite apenas números inteiros!')
                return

            if quantidade <= 0:
                print('A quantidade recebida deve ser maior que zero!')
                return

            material['quantidade'] += quantidade
            salvar_materiais()

            print('Entrada registrada com sucesso!')
            print('Novo estoque:', material['quantidade'])
            return

    print('Material não encontrado!')


def registrar_saida():
    print('\n--- REGISTRAR SAÍDA ---')

    codigo = input('Digite o código do material: ')

    for material in materiais:
        if material['codigo'] == codigo:
            print('Material encontrado!')

            try:
                quantidade = int(input('Quantidade retirada: '))
            except ValueError:
                print('Digite apenas números inteiros!')
                return

            if quantidade <= 0:
                print('A quantidade retirada deve ser maior que zero!')
                return

            if material['quantidade'] >= quantidade:
                material['quantidade'] -= quantidade
                salvar_materiais()
                print('Saída registrada com sucesso!')
                print('Novo estoque:', material['quantidade'])
            else:
                print('Estoque insuficiente!')

            return

    print('Material não encontrado!')

def carregar_materiais():
    global materiais

    try:
        with open('estoque.json', 'r', encoding='utf-8') as arquivo:
            materiais = json.load(arquivo)

    except FileNotFoundError:
        materiais = []

carregar_materiais()
menu()
