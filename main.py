from classes.participacao import Participacao
from classes.campeonato import Campeonato  #
from classes.contrato import Contrato
from classes.equipe import Equipe  #
from classes.jogador import Jogador  #
import pandas as pd
import matplotlib.pyplot as plt

# sugestão:
# faça uma funçao 'main' que executa as etapas, uma por uma.
# cada etapa deve ser uma funçao separada, que faz uma única coisa.
# exemplo:
# def main():
#     ler_arqs_entrada()
#     cria_contratos()
#     etc()
#     gera_csv_saida()
#     gera_graficos()
# assim fica muito mais fácil de entender o código, e principalmente muito mais fácil
# de testar e navegar o código.

# sugestão: para caminhos de arquivos, use Path, assim a implementação fica independente do S.O.
# pd.read_csv(Path("csvs", "equipes.csv"))
df_equipes = pd.read_csv("csvs/equipes.csv")
df_jogadores = pd.read_csv("csvs/jogadores.csv")
df_contratos = pd.read_csv("csvs/contratos.csv")
df_campeonatos = pd.read_csv("csvs/campeonatos.csv")
df_participacoes = pd.read_csv("csvs/participacoes.csv")

# print(df_participacoes.head(50))

# sugestão: em vez de inserir o objeto equipe na lista, depois atualizar saf e estadio,
# fazer ao contrário. Cria o objeto, atualiza o saf e estadio, depois insere na lista.
# assim vc nem precisa da variável indice.
# veja como fica no contratos!
equipes: list[Equipe] = []
for indice, row in df_equipes.iterrows():
    equipes.append(Equipe(row["nome"], row["cidade_sede"]))
    equipes[indice].saf = row["saf"]
    equipes[indice].estadio = row["nome_estadio"]

jogadores: list[Jogador] = []
for indice, row in df_jogadores.iterrows():
    jogadores.append(Jogador(row["nome"], row["data_nascimento"], row["cpf"]))
    jogadores[indice].n_amarelos = int(row["n_amarelos"])
    jogadores[indice].n_vermelhos = int(row["n_vermelhos"])

dicionario_jogadores_cpf = {j.cpf: j for j in jogadores}
dicionario_nome_equipes = {e.nome: e for e in equipes}


contratos: list[Contrato] = []
for indice, row in df_contratos.iterrows():
    # sugestão: o método 'get' do dicionario é o mesmo que por o elemento entre colchetes.
    # Essa forma de escrever funciona, mas não é muito pytonica. Eu acho que se usa o get
    # quando vc não sabe se a chave existe e não quer uma exception, mas não tenho certeza
    # absoluta.
    # dicionario_nome_equipes[row["nome_equipe"]]
    equipe_objeto = dicionario_nome_equipes.get(row["nome_equipe"])
    jogador_objeto = dicionario_jogadores_cpf.get(row["cpf"])

    contrato = Contrato(
        None, None, row["duracao"], row["data_inicio"], row["data_fim"], row["salario"]
    )
    contrato.equipe = equipe_objeto
    contrato.pessoa = jogador_objeto

    contratos.append(contrato)
    # essa linha abaixo poderia ser melhor. Um método na classe equipe para adicionar um contrato.
    # p. ex:
    #   equipe_obj.adc_contrato(contrato)
    equipe_objeto.contratos.append(contrato)


campeonato = Campeonato(df_campeonatos.loc[0, "nome"])


participacoes: list[Participacao] = []
for indice, row in df_participacoes.iterrows():
    equipe_objeto = dicionario_nome_equipes.get(row["equipe"])
    ano = int(row["ano"])

    participacoes.append(Participacao(ano, equipe_objeto, campeonato))

    participacoes[indice].vitorias = int(row["vitorias"])
    participacoes[indice].derrotas = int(row["derrotas"])
    participacoes[indice].empates = int(row["empates"])

campeonato.participacoes = participacoes

# sugestão: existe algum modo de abrir os arquivos que é um "overwrite"
# eu só não lembro qual é kkkk pesquisa aí! Outra coisa, o encoding utf-8
# já não é o padrão? acho que é desnecessário especificar utf-8.
# limpando arquivo
with open("campeoes.csv", "w") as file:
    pass

# criar csv campeoes, com encoding certo para nao ficar com �
with open("campeoes.csv", "w", encoding="utf-8") as file:
    file.write("nome_campeonato,ano,equipe_campea,pontuacao_obtida\n")
    for ano in range(2021, 2026):
        dados_campeao = campeonato.obter_campeao(ano)
        nome_equipe = dados_campeao[1].nome
        pontuacao = dados_campeao[0].calcular_pontos()
        file.write(f"{(campeonato.nome)},{ano},{nome_equipe},{pontuacao}\n")

# limpando arquivo
with open("rebaixados.csv", "w") as file:
    pass

# criar csv rebaixados, com encoding certo para nao ficar com �
with open("rebaixados.csv", "w", encoding="utf-8") as file:
    file.write("nome_campeonato,ano,rebaixado_1,rebaixado_2,rebaixado_3,rebaixado_4\n")
    for ano in range(2021, 2026):
        rebaixados = campeonato.obter_quatro_rebaixados(ano)
        file.write(f"{campeonato.nome},{ano},")
        for i in range(0, 3):
            file.write(f"{rebaixados[i].nome},")
        file.write(f"{rebaixados[3].nome}\n")

# limpando arquivo
with open("indisciplinados.csv", "w"):
    pass

# criar cvs indisciplinados, com encoding certo para nao ficar com �
with open("indisciplinados.csv", "w", encoding="utf-8") as file:
    file.write(
        "nome_campeonato,ano,equipe,nome_jogador,cartoes_amarelos,cartoes_vermelhos\n"
    )
    for ano in range(2021, 2026):
        camarada = campeonato.jogador_mais_indisciplinado(ano)

        nome_jogador = camarada[0].nome
        nome_jogador_filtrado = nome_jogador.split("_")[0]
        nome_equipe = camarada[1].nome
        cartoes_ama = camarada[0].n_amarelos
        cartoes_verm = camarada[0].n_vermelhos

        file.write(
            f"{campeonato.nome},{ano},{nome_equipe},{nome_jogador_filtrado},{cartoes_ama},{cartoes_verm}\n"
        )

# sugestão: segregar a geração de gráficos para outro script. Sua main já está
# gigante!
# 1. Gráfico de linhas: Pontuação x ano
df_campeoes = pd.read_csv("campeoes.csv")
anos = df_campeoes["ano"]
campeoes = df_campeoes["equipe_campea"]
pontuacoes = df_campeoes["pontuacao_obtida"]

plt.figure(figsize=(10, 6))
plt.plot(anos, pontuacoes, marker="o", color="black")
plt.xlabel("anos")
plt.ylabel("pontuação")
plt.xticks(anos.astype(int))  # só inteiros na coord x
for i in range(len(anos)):
    plt.annotate(
        campeoes[i],  # texto que vai aparecer
        (anos[i], pontuacoes[i]),  # coord (x, y) do ponto, é uma tupla
        textcoords="offset points",  # como posicionar o texto
        xytext=(0, 10),  # afasta o texto 10 pontos para cima do ponto
        ha="center",  # alinha o texto horizontalmente ao centro
        fontsize=9,
        weight="bold",
    )
plt.title("Linhas")
plt.show()

# 2. Gráfico de Dispersão: nº de rebaixados x cidade
df_rebaixados = pd.read_csv("rebaixados.csv")
rebaixados = []
for indice, row in df_rebaixados.iterrows():
    rebaixados.extend(
        [row["rebaixado_1"], row["rebaixado_2"], row["rebaixado_3"], row["rebaixado_4"]]
    )

equipes_objetos_rebaixados = []
for i in range(len(rebaixados)):
    equipes_objetos_rebaixados.append(dicionario_nome_equipes[rebaixados[i]])
    # print(equipes_objetos_rebaixados[i].cidade_sede)

cidades_sedes_rebaixados = []
for i in range(len(equipes_objetos_rebaixados)):
    if i % 4 == 0 and i != 0:
        cidades_sedes_rebaixados.append(int(2020 + i / 4))
    else:
        cidades_sedes_rebaixados.append(equipes_objetos_rebaixados[i].cidade_sede)
cidades_sedes_rebaixados.append(2025)

cidades_sedes_rebaixados_s_ano = []
for i in range(len(equipes_objetos_rebaixados)):
    cidades_sedes_rebaixados_s_ano.append(equipes_objetos_rebaixados[i].cidade_sede)

# print(cidades_sedes_rebaixados_s_ano)

# {'cidade_sede': frequencia}
contagem_cidades_sedes_rebaixados: dict = {}
for equipe in equipes_objetos_rebaixados:
    cidade_sede = equipe.cidade_sede
    if cidade_sede in contagem_cidades_sedes_rebaixados:
        contagem_cidades_sedes_rebaixados[cidade_sede] += 1
    else:
        contagem_cidades_sedes_rebaixados[cidade_sede] = 1

# print(contagem_cidades_sedes_rebaixados)
cidades_sedes_rebaixados_s_ano_s_repet = []
for c in cidades_sedes_rebaixados_s_ano:
    if c not in cidades_sedes_rebaixados_s_ano_s_repet:
        cidades_sedes_rebaixados_s_ano_s_repet.append(c)
# print(cidades_sedes_rebaixados_s_ano_s_repet)


plt.figure(figsize=(10, 6))
# Para colorir por nome, precisamos iterar ou mapear cores manualmente
colors = ["blue", "red", "green", "purple"]

for i, c in enumerate(
    cidades_sedes_rebaixados_s_ano_s_repet
):  # índice, elemento usando enumerate
    plt.scatter(
        c, contagem_cidades_sedes_rebaixados[c], s=100, color=colors[i], label=c
    )

plt.title("Dispersão")
plt.xlabel("Cidades")
plt.ylabel("Nº rebaixados")
plt.legend(title="Cidades")
plt.grid(True)
plt.show()

# 3. Gráfico de barras: Nº campeões x cidade

equipes_objetos_campeoes = []
for i in range(len(campeoes)):
    equipes_objetos_campeoes.append(dicionario_nome_equipes[campeoes[i]])
    # print(equipes_objetos_campeoes[i].cidade_sede)

cidades_sedes_campeos = []
for i in range(len(equipes_objetos_campeoes)):
    cidades_sedes_campeos.append(equipes_objetos_campeoes[i].cidade_sede)
# print(cidades_sedes_campeos)

cidades_sedes_campeos_s_repet = []
for c in cidades_sedes_campeos:
    if c not in cidades_sedes_campeos_s_repet:
        cidades_sedes_campeos_s_repet.append(c)
# print(cidades_sedes_campeos_s_repet)

# {'cidade_sede': frequencia}
contagem_cidades_sedes_campeoes: dict = {}
for equipe in equipes_objetos_campeoes:
    cidade_sede = equipe.cidade_sede
    if cidade_sede in contagem_cidades_sedes_campeoes:
        contagem_cidades_sedes_campeoes[cidade_sede] += 1
    else:
        contagem_cidades_sedes_campeoes[cidade_sede] = 1

plt.figure(figsize=(10, 6))
colors = ["skyblue", "lightcoral", "lightgreen", "gold"]

for i, c in enumerate(cidades_sedes_campeos_s_repet):
    plt.bar(c, contagem_cidades_sedes_campeoes[c], color=colors[i])

plt.title("Barras")
plt.xlabel("Cidade")
plt.ylabel("Nº campeõs")
plt.ylim(0, 10)  # Definir limite para notas de 0 a 10
plt.show()

# 4. Box Plot: Distribuição das pontuações do 4 primeiros colocados ano a ano

# df_campeoes = pd.read_csv('campeoes.csv')
# anos = df_campeoes['ano']
# campeoes = df_campeoes['equipe_campea']
# pontuacoes = df_campeoes['pontuacao_obtida']

# vou criar um csv para isso

# limpando arquivo
with open("quatro_primeiros.csv", "w"):
    pass

# criar cvs indisciplinados, com encoding certo para nao ficar com �
with open("quatro_primeiros.csv", "w", encoding="utf-8") as file:
    file.write(
        "nome_campeonato,ano,classificado_1,classificado_2,classificado_3,classificado_4\n"
    )
    for ano in anos:
        classificados = campeonato.obter_quatro_primeiros(ano)
        file.write(f"{campeonato.nome},{ano},")
        for i in range(0, 3):
            file.write(f"{classificados[i].nome},")
        file.write(f"{classificados[3].nome}\n")

df_classificados = pd.read_csv("quatro_primeiros.csv")
classificados = []
for indice, row in df_classificados.iterrows():
    classificados.extend(
        [
            row["classificado_1"],
            row["classificado_2"],
            row["classificado_3"],
            row["classificado_4"],
        ]
    )
# print(classificados)

equipes_objetos_classificados = []
for i in range(len(classificados)):
    equipes_objetos_classificados.append(dicionario_nome_equipes[classificados[i]])


# {objeto_participacao: participacao.calcular_pontos()}
# nem precisva disso, mas ja q fiz, vou usar
dicionario_participacao_pontuacao: dict = {}
for part in participacoes:
    pontuacao = part.calcular_pontos()
    dicionario_participacao_pontuacao[part] = pontuacao
    # print(part.equipe.nome, pontuacao)

# {ano, lista de objetos_pariticipacao}
dicionario_ano_participacoes: dict = {}
# lista de participacao dos classificados
participacoes_classificados = []
dicionario_ano_participacoes_classificados: dict = {}
for ano in anos:
    for part in participacoes:
        if part.ano == ano:
            if ano not in dicionario_ano_participacoes:
                dicionario_ano_participacoes[ano] = []

            dicionario_ano_participacoes[ano].append(part)

    participacoes_do_ano = dicionario_ano_participacoes.get(ano)
    for p in participacoes_do_ano:
        pontuacao = dicionario_participacao_pontuacao[p]
        # print(f"Equipe: {p.equipe.nome}, pontuacao: {pontuacao}, ano: {ano}")

        if p.equipe in equipes_objetos_classificados:
            participacoes_classificados.append(p)

    for pc in participacoes_classificados:
        if pc.ano == ano:
            if ano not in dicionario_ano_participacoes_classificados:
                dicionario_ano_participacoes_classificados[ano] = []
            dicionario_ano_participacoes_classificados[ano].append(pc)


# imprimir esse troço

"""for ano in dicionario_ano_participacoes_classificados:
    pc_ano:list = dicionario_ano_participacoes_classificados[ano]
    for p in pc_ano:
        print(f"{ano}, {p.equipe.nome}, {dicionario_participacao_pontuacao[p]}")
    print("\n")                         #deu certo
"""

# list de list comprehension
matriz_pontuacoes = [
    [p.calcular_pontos() for p in dicionario_ano_participacoes_classificados[anos[0]]],
    [p.calcular_pontos() for p in dicionario_ano_participacoes_classificados[anos[1]]],
    [p.calcular_pontos() for p in dicionario_ano_participacoes_classificados[anos[2]]],
    [p.calcular_pontos() for p in dicionario_ano_participacoes_classificados[anos[3]]],
    [p.calcular_pontos() for p in dicionario_ano_participacoes_classificados[anos[4]]],
]

plt.figure(figsize=(10, 6))
plt.boxplot(
    matriz_pontuacoes,
    tick_labels=["2021", "2022", "2023", "2024", "2025"],
    patch_artist=True,
    boxprops=dict(facecolor="lightblue"),
)

plt.title("Distribuição das pontuações (2021, 2022, 2023, 2024, 2025)")
plt.xlabel("Anos")
plt.ylabel("Pontuações")
plt.grid(axis="y", linestyle="--")
plt.show()


# trabalho mais difícil da minha vida
