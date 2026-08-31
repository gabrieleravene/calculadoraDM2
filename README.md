<h1> Calculadora de Risco de Diabetes Mellitus Tipo 2 </h1>

Programa desenvolvido em Python que estima o risco de um indivíduo desenvolver Diabetes Mellitus tipo 2 com base no **[FINDRISC]** (https://www.mdcalc.com/calc/4000/findrisc-finnish-diabetes-risk-score), um questionário que realiza avaliação através de fatores de risco clínicos e comportamentais.
Sua aplicação é simples, não invasiva e amplamente utilizada em contextos de rastreamento populacional e atenção primária.

Este projeto é para **fins educacionais**, com o intuito de praticar lógica de programação e sua aplicação a ciências da saúde.

<h2>Sobre o projeto</h2>

O cálculo é feito por meio de um sistema de pontuação, que leva em consideração:

> - Idade
> - IMC (Índice de Massa Corporal), calculado a partir de peso e altura
> - Sexo
> - Circunferência da cintura
> - Uso de medicação para pressão alta
> - Histórico de hiperglicemia
> - Histórico familiar de diabetes (e grau de parentesco)

<h2>Como executar</h2>

<ol> <li>Clone o repostiório:</li>
<code>
     git clone https://github.com/gabrieleravene/calculadoraDM2.git
</code>
  <li>Acesse a pasta do arquivo:</li>
<code>
     cd calculadoraDM2
</code>
  <li>Execute o script:</li>
<code>
  python calculadora.py
</code>
</ol>

<h2>Como funciona</h2>
O programa faz uma série de perguntas ao usuário pelo terminal e vai somando pontos conforme as respostas, seguindo faixas de risco pré-definidas para cada fator. Ao final, exibe a classificação de risco correspondente à pontuação total.

<h2>Tecnologia utilizada</h2>
<ol>
  <li>Python 3</li>
</ol>
