def calcular_dm2():
    print('Calculadora de risco de Diabetes Mellitus tipo 2')
    nome = input('Digite o seu nome: ')
    print(f'Olá, {nome}! Esse é um programa que avalia o risco de um indivíduo desenvolver Diabetes mellitus tipo 2.'
          'O valor do risco é baseado em estudos sobre o estilo de vida, histórico familiar e sua relação com a doença.'
          'Para isso, é necessário responder algumas questões sobre o estilo de vida e histórico familiar.')

    pontuacao = 0

    while True:
        try:
            idade = int(input('Para começarmos, qual a sua idade? '))
            break
        except ValueError:
            print('Valor inválido. Tente novamente.')

    risco_idade = {
        (0, 45): 0,
        (45, 54): 2,
        (54, 64): 3,
        (64, 110): 4
    }

    for intervalo, risco in risco_idade.items():
        if intervalo[0] <= idade < intervalo[1]:
            pontuacao += risco
            break

    while True:
        try:
            peso = float(input('Qual seu peso? '))
            altura = float(input('Qual sua altura? '))
            break
        except ValueError:
            print ('Valor inválido. Tente novamente.')

    imc = peso / (altura ** 2)

    risco_imc = {
        (0, 25): 0,
        (25, 30): 1,
        (30, 100): 3
    }

    for intervalo, risco in risco_imc.items():
        if intervalo[0] <= imc < intervalo[1]:
            pontuacao += risco
            break

    while True:
        try:
            sexo = input('Digite seu sexo (F/M): ').strip().upper()

            if sexo not in ("F", "M"):
                raise ValueError("Valor inválido. Digite apenas F ou M.")
            break

        except ValueError as erro:
            print(erro)

    while True:
        try:
           circ = int(input('Digite sua circunferência da cintura: '))
           break
        except ValueError:
            print('Valor inválido. Por favor, digite um valor númerico.')

    if sexo == 'F':
        risco_circ = {
            (0, 80): 0,
            (80, 88):  3,
            (88, 200): 4
        }

        for intervalo, risco in risco_circ.items():
            if intervalo[0] <= circ < intervalo[1]:
                pontuacao += risco
                break

    else:
        risco_circ = {
            (0, 94): 0,
            (94, 103): 3,
            (103, 300): 4
        }

        for intervalo, risco in risco_circ.items():
            if intervalo[0] <= circ < intervalo[1]:
                pontuacao += risco
                break

    while True:
        try:
            has = input('Toma medicamento para pressão alta? Digite S para sim e N para não.').strip().upper()

            if has not in ("S", "N"):
                raise ValueError('Valor inválido. Digite apenas S para sim e N para não.')
            break

        except ValueError as erro:
            print(erro)

    if has == 'S':
        pontuacao += 2

    while True:
        try:
            hipergli = input('Já teve quadro de hiperglicemia? Digite S para sim e N para não.').strip().upper()

            if hipergli not in ("S", "N"):
                raise ValueError('Valor inválido. Digite apenas S para sim e N para não.')
            break

        except ValueError as erro:
            print(erro)

    if hipergli == 'S':
        pontuacao += 5

    while True:
        try:
            historico_f = input('Há histórico familiar de diabetes? Digite S para sim e N para não.').strip().upper()

            if historico_f not in ("S", "N"):
                raise ValueError('Valor inválido. Por favor, digite apenas S para sim e N para naõ.')
            break

        except ValueError as erro:
            print(erro)

    if historico_f == 'S':
        while True:
            try:
               grau_f = int(input(
                'Qual grau familiar? Digite 1 para MÃE/PAI, IRMÃO(A) ou FILHO(A) de 1º grau e 2 para AVÓS, PRIMO OU TIOS de 1º grau.'))

               if grau_f not in (1,2):
                   raise ValueError('Valor inválido. Digite apenas 1 ou 2.')
               break

            except ValueError as erro:
                print(erro)

        if grau_f == 1:
            pontuacao += 5
        else:
            pontuacao += 3

    pontuacao_total = {
        (0, 6): 'O risco é baixo.',
        (7, 11): 'O risco é levemente elevado.',
        (12, 14): 'O risco é moderado.',
        (15, 20): 'O risco é alto.',
        (21, 26): 'O risco é muito alto.'
    }

    for intervalo, classificacao in pontuacao_total.items():
        if intervalo[0] <= pontuacao <= intervalo[1]:
            print(classificacao)
            break

if __name__ == '__main__':
    calcular_dm2()