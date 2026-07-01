from __future__ import annotations
from typing import TYPE_CHECKING, final

if TYPE_CHECKING:
    from classes.contrato import Contrato

@final
class Equipe:
  def __init__(self, nome, cidade_sede):
    self.__nome = ""
    self.__cidade_sede = ""
    self.__saf = False
    self.__estadio = None
    self.__contratos: list[Contrato] = []

    self.nome = nome
    self.cidade_sede = cidade_sede

  @property
  def contratos(self):
    return self.__contratos
  
  @contratos.setter
  def contratos(self, contratos: list[Contrato]):
    #limpando a lista para settar
    self.__contratos.clear()
    for cont in contratos:
      self.__contratos.append(cont)

  @property
  def nome(self):
    return self.__nome

  @nome.setter
  def nome(self, nome):
    self.__nome = nome

  @property
  def cidade_sede(self):
    return self.__cidade_sede

  @cidade_sede.setter
  def cidade_sede(self, cidade_sede):
    self.__cidade_sede = cidade_sede

  @property
  def saf(self):
    return self.__saf

  @saf.setter
  def saf(self, saf):
    self.__saf = saf

  @property
  def estadio(self):
    return self.__estadio

  @estadio.setter
  def estadio(self, estadio):
    self.__estadio = estadio

def custo_mensal(self, contratos):
  soma = 0
  for contrato in contratos:
    soma += contrato.salario
  return soma

def quantidade_titulos(self, campeonatos):
  soma = 0
  for campeonato in campeonatos:
    if self in campeonato.obter_campeao(campeonato.ano):
      soma += 1
  return soma
