import os


def exibir_nome_sentinel():
    print(r"""
  ____            _           _     ____             _   _            _ 
 |  _ \ _ __ ___ (_) ___  ___| |_  / ___|  ___ _ __ | |_(_)_ __   ___| |
 | |_) | '__/ _ \| |/ _ \/ __| __| \___ \ / _ \ '_ \| __| | '_ \ / _ \ |
 |  __/| | | (_) | |  __/ (__| |_   ___) |  __/ | | | |_| | | | |  __/ |
 |_|   |_|  \___// |\___|\___|\__| |____/ \___|_| |_|\__|_|_| |_|\___|_|
               |__/                                                     
""")


def main():
    os.system("cls")
    exibir_nome_sentinel()
    opcoes()
    escolher_opcao()


def opcoes():
    print("1- Sobre o Projeto")
    print("2- Cadastrar Usuário")
    print("3- Cadastrar Localidade")
    print("4- Consultar Cadastro")
    print("5- Calcular Risco de Alagamento")
    print("6- Histórico de Alertas")
    print("7- Emitir Alerta")
    print("8- Sair")


def escolher_opcao():
    escolha = int(input("\nEscolha uma opção(1-8): "))

    match escolha:
        case 1:
            sobre_projeto()
        case 2:
            cadastrar_usuario()
        case 3:
            cadastrar_localidade()
        case 4:
            consultar_cadastro()
        case 5:
            calcular_risco_alagamento()
        case 6:
            historico_de_alertas()
            voltar_menu()
        case 7:
            emitir_alerta()
            voltar_menu()
        case 8:
            print("\nSaindo do programa...")
            finalizar_programa()

def voltar_menu():
    input("Pressione Enter para voltar ao menu...")
    main()
    
def finalizar_programa():
    print("\nObrigado por utilizar o Project Sentinel...")
    

def sobre_projeto():
    os.system("cls")
    exibir_nome_sentinel()

    print("""
    PROJECT SENTINEL (System of Environmental, Tracking and Natural Events Log)

    O Project Sentinel é um sistema de monitoramento ambiental desenvolvido para identificar e prevenir riscos naturais.\n A plataforma permite cadastrar usuários e localidades, analisar indicadores ambientais e calcular níveis de risco.\n Com base nos dados informados, o sistema gera alertas preventivos e mantém um histórico de ocorrências registradas.\n O projeto aplica conceitos de programação em Python para auxiliar na gestão e prevenção de eventos ambientais.

    """)

    voltar_menu()


def cadastrar_usuario():
    os.system("cls")
    exibir_nome_sentinel()

    print("====== CADASTRO DO USUÁRIO ======\n")
    
    nome = input("Digite o nome do usuário: ")
    idade = int(input("Digite a idade do usuário: "))
    cpf = input("Digite o CPF do usuário: ")
    telefone = int(input("Digite o telefone do usuário: "))
    email = input("Digite o email do usuário: ")
    
    if idade < 18:
        print("\nUsuário menor de idade. Cadastro não permitido.")
        voltar_menu()
        return
    
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            print("\nCPF já cadastrado!")
            voltar_menu()
            return
    
    usuario = {
        "nome": nome,
        "idade": idade,
        "cpf": cpf,
        "telefone": telefone,
        "email": email
    }
    usuarios.append(usuario)
        
    print("\nUsuário cadastrado com sucesso!")
    voltar_menu()

def cadastrar_localidade():
    os.system("cls")
    exibir_nome_sentinel()

    print("====== CADASTRO DE LOCALIDADE ======\n")
    
    cpf = input("Digite o CPF do usuário responsável pela localidade: ")
    
    usuario_encontrado = False
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            usuario_encontrado = True
            print("\nCPF encontrado! Prosseguindo com o cadastro da localidade.")
            break
        else:
            print("\nCPF não encontrado. Cadastro de localidade não permitido.")
            voltar_menu()
            return
    
    rua = input("\nDigite a rua da localidade: ")
    numero = int(input("Digite o número da localidade: "))
    bairro = input("Digite o bairro da localidade: ")
    cep = int(input("Digite o CEP da sua localidade: "))
    municipio = input("Digite o município da localidade: ")
    estado = input("Digite o estado da localidade: ")
    pais = input("Digite o país da localidade: ")
    
    localidade = {
        "cpf": cpf,
        "rua": rua,
        "numero": numero,
        "bairro": bairro,
        "cep": cep,
        "municipio": municipio,
        "estado": estado,
        "pais": pais
    }
    localidades.append(localidade)
    
    
    print("\nLocalidade cadastrada com sucesso!")
    voltar_menu()

def consultar_cadastro():
    os.system("cls")
    exibir_nome_sentinel()

    print("====== CONSULTA DE CADASTRO ======\n")
    cpf = input("Digite o CPF do usuário para consulta: ")
    
    usuario_encontrado = False
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            usuario_encontrado = True
            print("\nCPF encontrado!")
            
            print("\n====== DADOS DO USUÁRIO ======")
            print(f"\nNome: {usuario['nome']}")
            print(f"Idade: {usuario['idade']}")
            print(f"CPF: {usuario['cpf']}")
            print(f"Telefone: {usuario['telefone']}")
            print(f"Email: {usuario['email']}")
        else:
            print("\nCPF não encontrado.")
            voltar_menu()
            return
        
    localidade_encontrada = False
    for localidade in localidades:
        if localidade["cpf"] == cpf:
            localidade_encontrada = True
            print("\n====== DADOS DA LOCALIDADE ======")
            print(f"\nRua: {localidade['rua']}")
            print(f"Número: {localidade['numero']}")
            print(f"Bairro: {localidade['bairro']}")
            print(f"CEP: {localidade['cep']}")
            print(f"Município: {localidade['municipio']}")
            print(f"Estado: {localidade['estado']}")
            print(f"País: {localidade['pais']}")
            
        else:
            print("\nLocalidade não encontrada ou não registrada.")
            voltar_menu()
            return    
    
    
    print("\nConsulta realizada com sucesso!")
    voltar_menu()

def calcular_risco_alagamento():
    os.system("cls")
    exibir_nome_sentinel()

    print("====== CÁLCULO DE RISCO DE ALAGAMENTO ======\n")
    
    cpf = input("Digite o CPF do usuário responsável pela localidade: ")
    
    usuario_encontrado = False
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            usuario_encontrado = True
            print(f"\nCPF encontrado!")
            print(f"Usuário: {usuario['nome']}")
            break

        if usuario_encontrado == False:
            print("\nCPF não encontrado. Cadastro de localidade não permitido.")
            voltar_menu()
            return
    for localidade in localidades:
        if localidade["cpf"] == cpf:
            print(f"\nLocalidade: {localidade['rua']}, {localidade['numero']} - {localidade['bairro']}, {localidade['municipio']}, {localidade['estado']}, {localidade['pais']}")
            break
        
    print("\n====== INDICADORES AMBIENTAIS ======\n")
    chuva = float(input("Digite a quantidade de chuva (0-100 mm): "))

    indice_lixo = int(input("Digite o índice de lixo (0-10): "))

    pontos_chuva = 0
    pontos_lixo = 0
    # Verificação de risco chuva

    if chuva <= 30:
        pontos_chuva = 1
    elif chuva <= 70:
        pontos_chuva = 2
    else:
        pontos_chuva = 3
    
    # Verificação de risco lixo

    if indice_lixo <= 3:
        pontos_lixo = 1
    elif indice_lixo <= 7:
        pontos_lixo = 2
    else:
        pontos_lixo = 3
    
    # Calcular Risco

    pontuacao_total = pontos_chuva + pontos_lixo

    if pontuacao_total <= 3:
        risco = "BAIXO"
        tipo_alerta = "Monitoramento"
    elif pontuacao_total <= 5:
        risco = "MÉDIO"
        tipo_alerta = "Preventivo"
    else:
        risco = "ALTO"
        tipo_alerta = "Emergência"

    print("\n====== RESULTADO ======\n")
    print(f"Pontuação Total: {pontuacao_total}")
    print(f"Nível de Risco: {risco}")
    print(f"Tipo de Alerta: {tipo_alerta}")

    alerta = {
    "cpf": cpf,
    "nome": usuario["nome"],
    "rua": localidade["rua"],
    "numero": localidade["numero"],
    "chuva_mm": chuva,
    "lixo": indice_lixo,
    "risco": risco,
    "tipo_alerta": tipo_alerta
    }

    historico_alertas.append(alerta)
    voltar_menu()        

def historico_de_alertas():
    os.system("cls")
    exibir_nome_sentinel()

    print("====== HISTÓRICO DE ALERTAS ======\n")
    

    if len(historico_alertas) == 0:
        print("Nenhum alerta registrado.")
        voltar_menu()
        return

    for alerta in historico_alertas:
        print(f"Usuário: {alerta['nome']}")
        print(f"CPF: {alerta['cpf']}")
        print(f"Endereço: {alerta['rua']}, {alerta['numero']}")
        print(f"Chuva: {alerta['chuva_mm']} mm")
        print(f"Índice de lixo: {alerta['lixo']}")
        print(f"Risco: {alerta['risco']}")
        print("-" * 40)

    voltar_menu()

def emitir_alerta():
    os.system("cls")
    exibir_nome_sentinel()

    print("====== EMITIR ALERTA ======\n")
    
    cpf = input("Digite o CPF do usuário: ")
    
    usuario_encontrado = False
    for alerta in historico_alertas:
        if alerta["cpf"] == cpf:
            usuario_encontrado = True
            print(f"\nCPF encontrado!")
            print(f"Usuário: {alerta['nome']}")
            break

        if usuario_encontrado == False:
            print("\nCPF não encontrado. Emitir alerta não permitido.")
            voltar_menu()
            return
    for localidade in localidades:
        if localidade["cpf"] == cpf:
            print(f"\nLocalidade: {localidade['rua']}, {localidade['numero']} - {localidade['bairro']}, {localidade['municipio']}, {localidade['estado']}, {localidade['pais']}")
            break

    print("\n===== ALERTA =====")

    if alerta["risco"] == "ALTO":
        print("\nAlerta de Emergência emitido! Evite transitar a região.")
    elif alerta["risco"] == "MÉDIO":
        print("\nAlerta Preventivo emitido! Fique atento às condições.")
    else:
        print("\nAlerta de Monitoramento emitido! Continue acompanhando as condições.")
    
    print(f"\nLocalidade: {alerta['rua']}, {alerta['numero']}")
    print(f"Nível de risco: {alerta['risco']}")

    voltar_menu()


# Listas Globais
usuarios = []
localidades = []
historico_alertas = []

# Chamada inicial do programa
main()
