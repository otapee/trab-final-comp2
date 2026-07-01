from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from classes.campeonato import Campeonato
    from classes.equipe import Equipe

class Participacao:
  def __init__(self, ano, equipe: Equipe, campeonato: Campeonato):
    self.__ano = 0
    self.__equipe: Equipe = None
    self.__campeonato: Campeonato = None
    self.__vitorias = 0
    self.__derrotas = 0
    self.__empates = 0

    self.ano = ano
    self.equipe = equipe
    self.campeonato = campeonato

  @property
  def equipe(self):
    return self.__equipe

  @equipe.setter
  def equipe(self, equipe: Equipe):
    self.__equipe = equipe

  @property
  def campeonato(self):
    return self.__campeonato

  @campeonato.setter
  def campeonato(self, campeonato):
    self.__campeonato = campeonato

  @property
  def ano(self):
    return self.__ano

  @ano.setter
  def ano(self, ano):
    if ano > 0:
      self.__ano = ano

  @property
  def vitorias(self):
    return self.__vitorias

  @vitorias.setter
  def vitorias(self, vitorias):
    if vitorias >= 0:
      self.__vitorias = vitorias

  @property
  def derrotas(self):
    return self.__derrotas

  @derrotas.setter
  def derrotas(self, derrotas):
    if derrotas >= 0:
      self.__derrotas = derrotas

  @property
  def empates(self):
    return self.__empates

  @empates.setter
  def empates(self, empates):
    if empates >= 0:
      self.__empates = empates

  def calcular_pontos(self):
    return 3*self.vitorias + self.empates