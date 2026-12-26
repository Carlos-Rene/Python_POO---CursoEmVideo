class Usuario:

    def __init__(self, nome:str, email:str):
        self.nome = nome
        self.email = email


class Aluno:

    def __init__(self, nome:str, curso:str, serie:str):
        self.nome = nome
        self.curso = curso
        self.serie = serie


class JSON:

    def exportar(self, dados:str):
        import json

        lista = []
        for item in dados:
            lista.append(item.__dict__)
        dados_formatados = json.dumps(lista, ensure_ascii=False, indent=2)

        return dados_formatados        


class XML:

    def exportar(self, dados:str):
        import xml.etree.ElementTree as ET

        nome = dados[0].__class__.__name__.lower() # <usuario>
        pai = ET.Element("dados") # <dados>
        for item in dados:
            filho = ET.SubElement(pai, nome) 
            for k, v in item.__dict__.items(): # chave: valor
                neto = ET.SubElement(filho, k)
                neto.text = str(v)
        ET.indent(pai, space='\t')
        txt = ET.tostring(pai, encoding="unicode", xml_declaration=True)

        return txt 


def exportar_dados(formato, dados):
    print(formato.exportar(dados))