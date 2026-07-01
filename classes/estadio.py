class Estadio:
  def __init__(self):
    self.__nome = ""
    self.__capacidade = 0

  @property
  def nome(self):
    return self.__nome

  @nome.setter
  def nome(self, nome):
    self.__nome = nome

  @property
  def capacidade(self):
    return self.__capacidade

  @capacidade.setter
  def capacidade(self, capacidade):
    if capacidade > 0:
      self.__capacidade = capacidade