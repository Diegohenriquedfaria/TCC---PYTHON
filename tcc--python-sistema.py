ARQUIVO = "arquivo.txt"

def salvar_dados(dados):

    with open(ARQUIVO, 'w') as arquivo:
        for empresa in dados:
            linha = f"{empresa['nome']},{empresa['cnpj']},{empresa['fundacao']},{empresa['tipo_de_empresa']},{empresa['endereco']},{empresa['telefone']}\n"
            arquivo.write(linha)

def carregar_dados():
   
    try:
        with open(ARQUIVO, 'r') as arquivo:
            dados = []
            for linha in arquivo:
                nome, cnpj, fundacao, tipo_de_empresa, endereco, telefone = linha.strip().split(",")
                dados.append({
                    'nome': nome,
                    'cnpj': int(cnpj),
                    'fundacao': fundacao,
                    'tipo_de_empresa': tipo_de_empresa,
                    'endereco': endereco,
                    'telefone': int(telefone)
                })
            return dados
    except FileNotFoundError:
        return []

def cadastrar_informacoes_empresa(dados):
    
    while True:
        try:
            nome = input('Digite o nome da empresa: ')
            cnpj = int(input('Digite o CNPJ da empresa (somente números): '))
            fundacao = input('Digite a data de fundação da empresa (DD/MM/AAAA): ')
            tipo_de_empresa = input('Digite o tipo da empresa: ')
            endereco = input('Digite o endereço da empresa: ')
            telefone = int(input('Digite o telefone da empresa (somente números): '))
            break
        except ValueError:
            print("Erro: Certifique-se de digitar os valores corretamente (CNPJ e telefone devem ser números).")
    
    dados.append({
        'nome': nome,
        'cnpj': cnpj,
        'fundacao': fundacao,
        'tipo_de_empresa': tipo_de_empresa,
        'endereco': endereco,
        'telefone': telefone
    })
    salvar_dados(dados)
    print(f"Empresa '{nome}' cadastrada com sucesso!")

def exibir_informacoes_empresa(dados):
   
    if not dados:
        print('Nenhuma empresa cadastrada.')
        return

    print('\n=== Informações das Empresas Cadastradas ===')
    for i, empresa in enumerate(dados, 1):
        print(f"\nEmpresa {i}:")
        print(f"  Nome: {empresa['nome']}")
        print(f"  CNPJ: {empresa['cnpj']}")
        print(f"  Fundação: {empresa['fundacao']}")
        print(f"  Tipo de Empresa: {empresa['tipo_de_empresa']}")
        print(f"  Endereço: {empresa['endereco']}")
        print(f"  Telefone: {empresa['telefone']}")

def menu():
    
    dados = carregar_dados()
    while True:
        print("\n=== Sistema de Gerenciamento da Empresa ===")
        print("1. Cadastrar Informações da Empresa")
        print("2. Exibir Informações das Empresas")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == '1':
            cadastrar_informacoes_empresa(dados)
        elif opcao == '2':
            exibir_informacoes_empresa(dados)
        elif opcao == '3':
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida! Tente novamente.")

menu()
