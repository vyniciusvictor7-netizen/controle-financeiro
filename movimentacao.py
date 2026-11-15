from datetime import datetime
import uuid

class Movimentacao():
    def __init__(self, descricao, valor, tipo):
        self.descricao = descricao
        self.valor = valor
        self.tipo = tipo
        data_hora = datetime.now()
        self.data_hora = data_hora.strftime('%Y-%m-%d %H:%M:%S')
        self.id = str(uuid.uuid4())

    @classmethod
    def de_dicionario(cls, dados):
        m = cls(dados["Descricao"],dados["Valor"], dados["Tipo"])
        m.data_hora = dados["DataHora"]
        m.id = dados["ID"]
        return m
    
    def para_dicionario(self):
        return {"Descricao":self.descricao, "Valor":self.valor, "Tipo":self.tipo, "DataHora":self.data_hora, "ID":self.id}
    
    def texto_exibicao(self, numero):
        data_objeto = datetime.strptime(self.data_hora, "%Y-%m-%d %H:%M:%S")
        mostrar_datahora = datetime.strftime(data_objeto, "%d/%m/%Y %H:%M")
        return f'{numero}. {self.descricao} - R$ {self.valor:.2f} - {self.tipo.capitalize()} - {mostrar_datahora}'