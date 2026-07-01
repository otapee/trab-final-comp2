from classes.pessoa import Pessoa

class Jogador(Pessoa):
  def __init__(self, nome, data_nascimento, cpf):
    super().__init__(nome, data_nascimento, cpf)

    self.__gols_pro = 0
    self.__gols_contra = 0
    self.__lesionado = False

  @property
  def gols_pro(self):
    return self.__gols_pro

  @gols_pro.setter
  def gols_pro(self, gols_pro):
    if gols_pro >= 0:
      self.__gols_pro = gols_pro

  @property
  def gols_contra(self):
    return self.__gols_contra

  @gols_contra.setter
  def gols_contra(self, gols_contra):
    if gols_contra >= 0:
      self.__gols_contra = gols_contra

  @property
  def lesionado(self):
    return self.__lesionado

  @lesionado.setter
  def lesionado(self, lesionado):
    self.__lesionado = lesionado

  def avaliar(self):
    return super().avaliar() + self.__gols_pro - self.__gols_contra