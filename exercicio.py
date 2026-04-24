#POKEDEX - Sistema de Gerenciamento

# Como executar:
# 1. Certifique-se de ter o Python instalado
# 2. Salve este arquivo como exercicio.py
# 3. Abra o terminal na pasta do arquivo
# 4. Execute: python exercicio.py
#
# Dependências:
# - Nenhuma (usa apenas Python padrão)


# Lista que armazena todos os pokémons (cada um é um dicionário)
pokedex = []

# Lista que armazena o histórico de capturas (tuplas: nome, quantidade)
historico = []


def adicionar_pokemon():
    # .strip() remove espaços e .lower() padroniza (evita erro de comparação)
    nome = input("Digite o nome do Pokémon: ").strip().lower()
    tipo = input("Digite o tipo do Pokémon: ").strip()

    # try/except evita erro se o usuário digitar texto
    try:
        nivel = int(input("Digite o nível do Pokémon (1-100): "))
    except ValueError:
        print("Erro: digite apenas números.")
        return  # sai da função

    # validação do nível
    if 1 <= nivel <= 100:
        # criando um dicionário para o Pokémon
        pokemon = {
            "nome": nome,
            "tipo": tipo,
            "nivel": nivel,
            "capturas": 0
        }

        # adiciona na lista
        pokedex.append(pokemon)
        print(f"Pokémon {nome} adicionado com sucesso!")
    else:
        print("Erro: o nível deve ser entre 1 e 100.")


def listar_pokemon():
    # verifica se a lista não está vazia
    if pokedex:
        # sorted ordena a lista pelo nome usando lambda
        for pokemon in sorted(pokedex, key=lambda p: p['nome']):
            print(f"{pokemon['nome']} - {pokemon['tipo']} - Nível {pokemon['nivel']}")
    else:
        print("Nenhum Pokémon cadastrado.")


def remover_pokemon():
    nome = input("Digite o nome do Pokémon: ").strip().lower()

    # percorre a lista procurando o Pokémon
    for pokemon in pokedex:
        if pokemon['nome'] == nome:
            # remove o Pokémon da lista
            pokedex.remove(pokemon)
            print("Pokémon removido com sucesso!")
            return  # encerra a função

    # se não encontrou
    print("Pokémon não encontrado.")


def atualizar_nivel():
    nome = input("Digite o nome do Pokémon: ").strip().lower()

    for pokemon in pokedex:
        if pokemon['nome'] == nome:

            try:
                novo_nivel = int(input("Novo nível (1-100): "))
            except ValueError:
                print("Digite apenas números.")
                return

            # valida o nível
            if 1 <= novo_nivel <= 100:
                pokemon['nivel'] = novo_nivel  # atualiza valor
                print("Nível atualizado!")
            else:
                print("Nível inválido.")

            return  # encerra após encontrar

    print("Pokémon não encontrado.")


def registrar_captura():
    nome = input("Digite o nome do Pokémon: ").strip().lower()

    for pokemon in pokedex:
        if pokemon['nome'] == nome:

            try:
                capturas = int(input("Quantidade capturada: "))
            except ValueError:
                print("Digite apenas números.")
                return

            if capturas > 0:
                # soma as capturas
                pokemon['capturas'] += capturas

                # salva no histórico (tupla: nome + quantidade)
                historico.append((nome, capturas))

                print("Captura registrada!")
            else:
                print("Número inválido.")

            return

    print("Pokémon não encontrado.")


def exibir_historico_capturas():
    # verifica se há histórico
    if historico:
        print("\n=== HISTÓRICO ===")

        # percorre a lista de histórico
        for nome, qtd in historico:
            print(f"{nome} - {qtd} captura(s)")
    else:
        print("Nenhum histórico registrado.")


def sair():
    print("Saindo...")
    exit()  # encerra o programa


# ================= MENU PRINCIPAL =================
while True:
    print("\n=== POKÉDEX ===")
    print("1. Adicionar Pokémon")
    print("2. Listar Pokémons")
    print("3. Remover Pokémon")
    print("4. Atualizar nível")
    print("5. Registrar captura")
    print("6. Exibir histórico")
    print("7. Sair")

    # recebe a opção do usuário
    opcao = input("Escolha: ").strip()

    # chama a função correspondente
    if opcao == "1":
        adicionar_pokemon()
    elif opcao == "2":
        listar_pokemon()
    elif opcao == "3":
        remover_pokemon()
    elif opcao == "4":
        atualizar_nivel()
    elif opcao == "5":
        registrar_captura()
    elif opcao == "6":
        exibir_historico_capturas()
    elif opcao == "7":
        sair()
    else:
        print("Opção inválida.")