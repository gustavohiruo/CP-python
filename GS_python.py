# GS 2025 - PYTHON
# Sistema de Cadastro e Análise de Profissões do Futuro
# Integrantes: Gustavo Hiruo RM:567625, Gabriel Amparo RM:568274, Enrico RM:566824

# Questão 1: Cadastro de Profissões
def cadastrar_profissoes():
    """
    Função que permite o cadastro de profissões com suas respectivas taxas de crescimento.
    Retorna uma lista de dicionários contendo os dados das profissões cadastradas.
    """
    profissoes = []  # Lista para armazenar as profissões

    print("\n=== CADASTRO DE PROFISSÕES ===")
    print("Digite 'sair' no nome da profissão para encerrar o cadastro.\n")

    while True:
        # Solicita o nome da profissão
        nome = input("Nome da profissão: ")

        # Verifica se o usuário deseja sair
        if nome == "sair":
            break

        # Valida se o nome não está vazio
        if not nome:
            print("Nome inválido! Tente novamente.\n")
            continue

        # Solicita a taxa de crescimento com validação
        while True:
            try:
                taxa = float(input("Taxa de crescimento (em %): "))
                break
            except ValueError:
                print("Valor inválido! Digite um número.\n")

        # Adiciona a profissão na lista como um dicionário
        profissoes.append({
            "nome": nome,
            "taxa_crescimento": taxa
        })

        print(f"Profissão '{nome}' cadastrada com sucesso!\n")

    return profissoes


# Questão 2: Filtragem de Profissões
def filtrar_profissoes(lista_profissoes, taxa_minima):
    """
    Filtra profissões com base em uma taxa mínima de crescimento.

    Parâmetros:
    - lista_profissoes: lista de dicionários com as profissões
    - taxa_minima: taxa mínima de crescimento para filtrar

    Retorna uma nova lista com apenas as profissões filtradas.
    """
    profissoes_filtradas = []  # Lista para armazenar profissões filtradas

    # Itera sobre cada profissão na lista
    for profissao in lista_profissoes:
        # Verifica se a taxa de crescimento atende ao critério
        if profissao["taxa_crescimento"] >= taxa_minima:
            profissoes_filtradas.append(profissao)

    return profissoes_filtradas


# NOVA FUNÇÃO: Retorna informações do HumanTwin
def obter_informacoes_humantwin():
    """
    Retorna as informações principais do projeto HumanTwin.

    Retorna um dicionário com a descrição e os pilares do HumanTwin.
    """
    informacoes = {
        "descricao": "O HumanTwin é um gêmeo digital profissional que utiliza inteligência artificial para mapear habilidades, prever tendências de carreira e orientar a evolução profissional em tempo real.",
        "pilares": [
            {
                "nome": "Diagnóstico Inteligente",
                "descricao": "Cria um modelo digital do usuário analisando experiências, competências, gaps e potenciais evolutivos."
            },
            {
                "nome": "Previsão do Futuro da Carreira",
                "descricao": "Monitora tendências do mercado, avalia risco de automação e identifica funções emergentes compatíveis."
            },
            {
                "nome": "Trilhas Evolutivas Personalizadas",
                "descricao": "Propõe um plano semanal de desenvolvimento baseado em micro-habilidades, cursos rápidos, certificações e desafios práticos."
            },
            {
                "nome": "Sistema de Alertas Proativos",
                "descricao": "Envia notificações e recomendações imediatas em caso de mudanças relevantes do mercado."
            }
        ]
    }

    return informacoes


# Questão 3: Cálculo do Crescimento Total
def calcular_crescimento_total(lista_profissoes):
    """
    Calcula a soma total das taxas de crescimento de todas as profissões.

    Parâmetros:
    - lista_profissoes: lista de dicionários com as profissões

    Retorna a soma das taxas de crescimento.
    """
    soma_total = 0  # Variável para acumular a soma

    # Itera sobre cada profissão usando laço for
    for profissao in lista_profissoes:
        soma_total += profissao["taxa_crescimento"]

    return soma_total


# Questão 4: Exibição de Dados
def exibir_profissoes(lista_profissoes):
    """
    Exibe as profissões e suas informações de forma formatada.

    Parâmetros:
    - lista_profissoes: lista de dicionários com as profissões
    """
    print("\n" + "=" * 50)
    print("PROFISSÕES CADASTRADAS")
    print("=" * 50)

    # Verifica se há profissões na lista
    if not lista_profissoes:
        print("Nenhuma profissão cadastrada.")
        return

    # Itera sobre cada profissão usando laço for
    for i, profissao in enumerate(lista_profissoes, 1):
        print(f"\n{i}. Profissão: {profissao['nome']}")
        print(f"   Taxa de Crescimento: {profissao['taxa_crescimento']:.2f}%")

    print("=" * 50 + "\n")


# Questão 5: Programa Principal
def menu_principal():
    """
    Função principal que gerencia o fluxo do programa.
    Mantém o programa ativo até que o usuário escolha sair.
    """
    profissoes = []  # Lista de profissões (inicialmente vazia)

    print("=" * 50)
    print("SISTEMA DE ANÁLISE DE PROFISSÕES DO FUTURO")
    print("=" * 50)

    # Loop principal do programa
    while True:
        print("\n--- MENU PRINCIPAL ---")
        print("1. Cadastrar profissões")
        print("2. Filtrar profissões por taxa de crescimento")
        print("3. Exibir informações do HumanTwin")
        print("4. Exibir todas as profissões cadastradas")
        print("5. Calcular crescimento total")
        print("6. Sair")

        opcao = input("\nEscolha uma opção: ")

        # Estrutura de decisão match-case (Python 3.10+)
        match opcao:
            case "1":
                # Cadastra novas profissões
                novas_profissoes = cadastrar_profissoes()
                profissoes.extend(novas_profissoes)
                print(f"\n{len(novas_profissoes)} profissão(ões) cadastrada(s)!")

            case "2":
                # Filtra profissões por taxa mínima
                if not profissoes:
                    print("\nNenhuma profissão cadastrada ainda!")
                else:
                    while True:
                        try:
                            taxa_min = float(input("\nDigite a taxa mínima de crescimento (%): "))
                            break
                        except ValueError:
                            print("Valor inválido! Digite um número.")

                    # Filtra as profissões
                    filtradas = filtrar_profissoes(profissoes, taxa_min)

                    # Exibe os resultados
                    if filtradas:
                        print(f"\nEncontradas {len(filtradas)} profissão(ões) com taxa >= {taxa_min}%")
                        exibir_profissoes(filtradas)

                        # Calcula e exibe o crescimento total das filtradas
                        crescimento = calcular_crescimento_total(filtradas)
                        print(f"Crescimento total das profissões filtradas: {crescimento:.2f}%")
                    else:
                        print(f"\nNenhuma profissão encontrada com taxa >= {taxa_min}%")

            case "3":
                # Exibe informações do HumanTwin
                print("\n" + "=" * 60)
                print("INFORMAÇÕES DO HUMANTWIN")
                print("=" * 60)

                info = obter_informacoes_humantwin()

                print(f"\n{info['descricao']}")
                print(f"\n{'Pilares:':^60}")
                print("-" * 60)

                for i, pilar in enumerate(info['pilares'], 1):
                    print(f"\n{i}. {pilar['nome']}")
                    print(f"   {pilar['descricao']}")

                print("\n" + "=" * 60 + "\n")

            case "4":
                # Exibe todas as profissões
                if not profissoes:
                    print("\nNenhuma profissão cadastrada ainda!")
                else:
                    exibir_profissoes(profissoes)

            case "5":
                # Calcula o crescimento total
                if not profissoes:
                    print("\nNenhuma profissão cadastrada ainda!")
                else:
                    crescimento = calcular_crescimento_total(profissoes)
                    print(f"\nCrescimento total de todas as profissões: {crescimento:.2f}%")

            case "6":
                # Encerra o programa
                print("\nEncerrando o programa. Até logo!")
                break

            case _:
                # Opção inválida
                print("\nOpção inválida! Escolha uma opção de 1 a 6.")


menu_principal()