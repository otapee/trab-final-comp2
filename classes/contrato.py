from __future__ import annotations
from typing import TYPE_CHECKING
from classes.pessoa import Pessoa

if TYPE_CHECKING:
    from classes.equipe import Equipe

from classes.jogador import Jogador
from classes.tecnico import Tecnico

class Contrato:
  def __init__(self, pessoa: Pessoa, equipe: Equipe, duracao, data_inicio, data_fim, salario):
    self.__pessoa = None
    self.__equipe = None
    self.__duracao = 0
    self.__data_inicio = ""
    self.__data_fim = ""
    self.__salario = 0

    self.pessoa = pessoa
    self.equipe = equipe
    self.duracao = duracao
    self.data_inicio = data_inicio
    self.data_fim = data_fim
    self.salario = salario

  @property
  def pessoa(self):
    return self.__pessoa

  @pessoa.setter
  def pessoa(self, pessoa):
    self.__pessoa = pessoa

  @property
  def equipe(self):
    return self.__equipe

  @equipe.setter
  def equipe(self, equipe):
    self.__equipe = equipe

  @property
  def duracao(self):
    return self.__duracao

  @duracao.setter
  def duracao(self, duracao):
    if duracao > 0:
      self.__duracao = duracao

    @property
    def data_inicio(self):
      return self.__data_inicio

    @data_inicio.setter
    def data_inicio(self, data_inicio):
      self.__data_inicio = data_inicio

  @property
  def data_fim(self):
    return self.__data_fim

  @data_fim.setter
  def data_fim(self, data_fim):
    self.__data_fim = data_fim

  @property
  def salario(self):
    return self.__salario

  @salario.setter
  def salario(self, salario):
      if salario > 0:
        self.__salario = salario