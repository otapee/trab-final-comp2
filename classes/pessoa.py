from abc import ABC, abstractmethod

class Pessoa(ABC):
    def __init__(self, nome, data_nascimento, cpf):
        self.__nome = ""
        self.__data_nascimento = ""
        self.__cpf = ""
        self.__n_amarelos = 0
        self.__n_vermelhos = 0

        self.nome = nome
        self.data_nascimento = data_nascimento
        self.cpf = cpf

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, nome):
        self.__nome = nome

    @property
    def data_nascimento(self):
        return self.__data_nascimento

    @data_nascimento.setter
    def data_nascimento(self, data_nascimento):
        self.__data_nascimento = data_nascimento

    @property
    def cpf(self):
        return self.__cpf

    @cpf.setter
    def cpf(self, cpf):
        self.__cpf = cpf

    @property
    def n_amarelos(self):
        return self.__n_amarelos

    @n_amarelos.setter
    def n_amarelos(self, n_amarelos):
      if n_amarelos >= 0:
        self.__n_amarelos = n_amarelos

    @property
    def n_vermelhos(self):
        return self.__n_vermelhos

    @n_vermelhos.setter
    def n_vermelhos(self, n_vermelhos):
      if n_vermelhos >= 0:
        self.__n_vermelhos = n_vermelhos

    def avaliar(self):
      return -1*self.__n_amarelos - 2*self.__n_vermelhos