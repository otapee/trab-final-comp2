from classes.pessoa import Pessoa

class Tecnico(Pessoa):
  def __init__(self, nome, data_nascimento, cpf):
    super().__init__(nome, data_nascimento, cpf)