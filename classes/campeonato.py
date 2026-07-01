from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from classes.participacao import Participacao

class Campeonato:
  def __init__(self, nome):
    self.__nome = ""
    self.__participacoes: list[Participacao] = []

    self.nome = nome

  @property
  def participacoes(self):
    return self.__participacoes

  @participacoes.setter
  def participacoes(self, parts: list[Participacao]):
    if len(parts) < 4:
      raise Exception("O número de equipes deve ser no mínimo 4")
      return
    
    #limpando a lista para settar
    self.__participacoes.clear()
    for part in parts:
      self.__participacoes.append(part)

    #ordenando
    self.__participacoes.sort(key = lambda p: p.calcular_pontos(), reverse=True)

  @property
  def nome(self):
    return self.__nome

  @nome.setter
  def nome(self, nome):
    self.__nome = nome

  def obter_participacoes_ano_sorted(self, ano):
    ano = int(ano)
    #list comprehension e sort (criterio de pontuacao, maior > menor)
    participacoes_ano = [p for p in self.participacoes if p.ano == ano]
    #retorno: list[Participacao]
    return sorted(participacoes_ano, key = lambda p: p.calcular_pontos(), reverse=True)
  
  
  def obter_campeao(self, ano):
    lista_ordenada = self.obter_participacoes_ano_sorted(ano)
    
    campeao = lista_ordenada[0]
    
    #retorno tupla(Participacao, Equipe)
    return (campeao, campeao.equipe)
    

  def obter_quatro_primeiros(self, ano):
    participacoes = self.obter_participacoes_ano_sorted(ano)[0:4]

    #retorno list[Equipe]
    return [p.equipe for p in participacoes]

  def obter_quatro_rebaixados(self, ano):
    participacoes = self.obter_participacoes_ano_sorted(ano)[-1:-5:-1]

    #retorno list[Equipe]
    return [p.equipe for p in participacoes]

  def jogador_mais_indisciplinado(self, ano):
    participacoes = self.obter_participacoes_ano_sorted(ano)
    #list comprehension
    contratos_do_ano = [
        contrato 
        for part in participacoes
        for contrato in part.equipe.contratos
    ]

    contrato_pior = min(contratos_do_ano, key=lambda c: c.pessoa.avaliar())
    
    jogador_pior = contrato_pior.pessoa
    equipe_pior = contrato_pior.equipe
    
    #retorno: (j: Jogador, e: Equipe)
    return (jogador_pior, equipe_pior)
