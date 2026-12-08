from datetime import date, datetime
from bs4 import BeautifulSoup

class Serie:
    def __init__(self, nome, idioma, generos, duracao_por_episodio, estreia, avaliacao, onde_assistir, imagem_capa, sinopse):

        self._nome = self._validar_string(nome, "nome")
        self._idioma = self._validar_string(idioma, "idioma")
        self._generos = self._validar_lista(generos, "gêneros")
        self._duracao_por_episodio = self._validar_int(duracao_por_episodio, "duração por episódio")
        self._estreia = self._validar_data(estreia, "estreia")
        self._avaliacao = self._validar_avaliacao(avaliacao, "avaliação")
        self._onde_assistir = (self._validar_lista(onde_assistir, "onde assistir") if onde_assistir is not None else None)
        self._imagem_capa = self._validar_string(imagem_capa, "imagem da capa")
        self._sinopse = self._validar_string(sinopse, "sinopse")

    # =========================================================
    
    # Validaçãao

    @staticmethod
    def _validar_string(valor, atributo):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"O atributo {atributo} deve ser um texto não vazio!")
        
        # Remover tags HTML e espaços em branco extras (aprendemos com o prof Rafael)
        return BeautifulSoup(valor, "html.parser").get_text(strip=True)


    @staticmethod
    def _validar_int(valor, atributo):
        if type(valor) is not int or valor <= 0:
            raise ValueError(f"O atributo {atributo} deve ser um número inteiro positivo.")
        return valor

    @staticmethod
    def _validar_avaliacao(valor, atributo):
        if (not isinstance(valor, (int, float)) or not 0 <= valor <= 10):
            raise ValueError(f"O atributo {atributo} deve ser um número entre 0 e 10.")
        return float(valor)

    @staticmethod
    def _validar_lista(valor, atributo):
        if not isinstance(valor, list) or len(valor) == 0:
            raise ValueError(
                f"O atributo {atributo} deve ser uma lista de textos não vazios!"
            )
        for item in valor:
            if not isinstance(item, str) or not item.strip():
                raise ValueError(
                    f"O atributo {atributo} deve ser uma lista de textos não vazios!"
                )
        return [item.strip() for item in valor]
    
    @staticmethod
    def _validar_data(valor, atributo):
        if valor is None:
            return None
        
        try:
            return datetime.strptime(valor, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError(f"O atributo {atributo} deve ser uma data no formato 'AAAA-MM-DD'!")

    # ========================================================
    
    # Propriedades de leitura (@property)
    
    @property
    def nome(self):
        return self._nome
    
    @property
    def idioma(self):
        return self._idioma
    
    @property
    def generos(self):
        return self._generos
        
    @property
    def duracao_por_episodio(self):
        return self._duracao_por_episodio
        
    @property
    def estreia(self):
        return self._estreia
        
    @property
    def avaliacao(self):
        return self._avaliacao
    
    @property
    def onde_assistir(self):
        return self._onde_assistir
    
    @property
    def imagem_capa(self):
        return self._imagem_capa
    
    @property
    def sinopse(self):
        return self._sinopse
    
    #=========================================================================================#
        
    # Representação textual do objeto (__str__)
        
    def __str__(self):
        return (f"{self._nome} ({self._estreia.strftime('%Y')}) - {', '.join(self._generos)} - {self._idioma} - {self._duracao_por_episodio} min por episódio - Avaliação: {self._avaliacao}/10")
        
     #=========================================================================================#
    
    # Métodfos de exibição de atributos
    
    def mostrar_nome(self):
        print(f"Nome: {self._nome}")

    def mostrar_idioma(self):
        print(f"Idioma: {self._idioma}")

    def mostrar_generos(self):
        print(f"Gêneros: {', '.join(self._generos)}")

    def mostrar_duracao_por_episodio(self):
        print(f"Duração por episódio: {self._duracao_por_episodio} minutos")

    def mostrar_estreia(self):
        if self._estreia:
            print(f"Estreia: {self._estreia.strftime('%d de %b de %Y')}")
        else:
            print("Estreia: Data de estreia não informada")

    def mostrar_avaliacao(self):
        print(f"Avaliação: {self._avaliacao}/10")

    def mostrar_onde_assistir(self):
        if self._onde_assistir:
            print(f"Onde assistir: {', '.join(self._onde_assistir)}")
        else:
            print("Onde assistir: Informação não disponível")
            
    def mostrar_imagem_capa(self):
        print(f"Imagem da capa: {self._imagem_capa}")

    def mostrar_sinopse(self):
        print(f"Sinopse: {self._sinopse}")
        
    #  Método para mostrar todas as informações
    def mostrar_detalhes(self):
        self.mostrar_nome()
        self.mostrar_idioma()
        self.mostrar_generos()
        self.mostrar_duracao_por_episodio()
        self.mostrar_estreia()
        self.mostrar_avaliacao()
        self.mostrar_onde_assistir()
        self.mostrar_imagem_capa()
        self.mostrar_sinopse()
        
    #=========================================================================================#
    
    # Métodos de Alterações
    
    def alterar_nome(self, novo_nome):
        self._nome = self._validar_string(novo_nome, "nome")
        print(f"Nome atualizado para: {self._nome}")
        
    def alterar_idioma(self, novo_idioma):
        self._idioma = self._validar_string(novo_idioma, "idioma")
        print(f"Idioma atualizado para: {self._idioma}")
        
    def alterar_generos(self, novos_generos):
        self._generos = self._validar_lista(novos_generos, "gêneros")
        print(f"Gêneros atualizados para: {', '.join(self._generos)}")

    def alterar_duracao_por_episodio(self, nova_duracao):
        self._duracao_por_episodio = self._validar_int(nova_duracao, "duração por episódio")
        print(f"Duração por episódio atualizada para: {self._duracao_por_episodio} minutos")

    def alterar_estreia(self, nova_estreia):
        self._estreia = self._validar_data(nova_estreia, "estreia")
        print(f"Estreia atualizada para: {self._estreia}")

    def alterar_avaliacao(self, nova_avaliacao):
        self._avaliacao = self._validar_avaliacao(nova_avaliacao, "avaliação")
        print(f"Avaliação atualizada para: {self._avaliacao}/10")

    def alterar_onde_assistir(self, novo_onde_assistir):
        self._onde_assistir = self._validar_lista(novo_onde_assistir, "onde assistir")
        print(f"Onde assistir atualizado para: {', '.join(self._onde_assistir)}")

    def alterar_imagem_capa(self, nova_imagem_capa):
        self._imagem_capa = self._validar_string(nova_imagem_capa, "imagem da capa")
        print(f"Imagem da capa atualizada para: {self._imagem_capa}")

    def alterar_sinopse(self, nova_sinopse):
        self._sinopse = self._validar_string(nova_sinopse, "sinopse")
        print(f"Sinopse atualizada para: {self._sinopse}")
        
    
    #=========================================================================================#       