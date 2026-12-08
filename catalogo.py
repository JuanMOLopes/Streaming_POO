import csv
import ast
from serie import Serie

class Catalogo:
    def __init__(self):
        self.series = []
        self.serie_atual = None
        self.assistida = {}
        self.interesses = []
        
    #=========================================================================================#
        
    @staticmethod
    def _normalizar(texto): 
        return texto.strip().lower()
    
    def _normalizar_lista(self, lista):
        return [self._normalizar(item) for item in lista]
    
    def verificar_duplicidade(self, serie):
        if not isinstance(serie, Serie):
            raise TypeError('É necessário informar um objeto da classe Serie.')
        
        for cadastrada in self.series:
            if (self._normalizar(cadastrada.nome) == self._normalizar(serie.nome) and 
                self._normalizar(cadastrada.idioma) == self._normalizar(serie.idioma) and 
                self._normalizar_lista(cadastrada.generos) == self._normalizar_lista(serie.generos) and 
                cadastrada.duracao_por_episodio == serie.duracao_por_episodio and 
                cadastrada.estreia == serie.estreia and
                cadastrada.onde_assistir == serie.onde_assistir):
                return True
        return False
    
    #=========================================================================================#

    def adicionar_serie(self, serie):
        # Validação
        if not isinstance(serie, Serie):
            raise ValueError('É necessário informar um objeto da classe Serie.')
        
        if self.verificar_duplicidade(serie):
            print(f'Cadastro não realizado! A série "{serie.nome}" já está cadastrada no catálogo.')
            return False
      
        self.series.append(serie)
        self.assistida[serie] = 0
        
        print(f'A série "{serie.nome}" foi adicionada ao catálogo com sucesso!')
    
    def remover_serie(self, serie):
        # Verificando se não existe no catálogo
        if serie not in self.series:
            print(f'A série "{serie.nome}" não está cadastrada no catálogo!')
            return False
    
        # Verificando se a série a ser removida é a série atual
        if self.serie_atual is serie:
            self.serie_atual = None
            
        # Remover dos interesses
        if serie in self.interesses:
            self.interesses.remove(serie)
        
        # Removendo de reproduções e da lista
        self.assistida.pop(serie, None)
        self.series.remove(serie)
        return True
    
    #=========================================================================================#
    
    def assistir(self, serie):
        if serie not in self.series:
            print("A série não está cadastrada no catálogo!")
            return False
        
        if self.serie_atual is serie:
            print(f'Você já está assistindo a série "{serie.nome}".')
            return False
        
        self.serie_atual = serie
        self.assistida[serie] += 1
        print(f'Assistindo: "{serie.nome}"')
        return True
    
    def pausar(self):
        if self.serie_atual is None:
            print("Nenhuma série está sendo assistida no momento.")
            return False
        
        print(f'Pausando a série "{self.serie_atual.nome}".')
        self.serie_atual = None
        return True
    
    #=========================================================================================#
    
    def listar_series(self):
            for serie in self.series:
                print(serie)
                
    #=========================================================================================#
    
    def adicionar_interesse(self, serie):
        if serie not in self.series or serie in self.interesses:
            return False
        self.interesses.append(serie)
        return True
    
    def remover_interesse(self, serie):
        if serie not in self.interesses:
            return False
        self.interesses.remove(serie)
        return True
    
    def listar_interesses(self):
        if not self.interesses:
            print("Nenhuma série na lista de interesses.")
            return
        for serie in self.interesses:
            print(serie)
            
    #=========================================================================================#
    
    # Filtros
    
    def filtrar_por_nome(self, termo):
        termo = self._normalizar(termo)
        
        return [serie for serie in self.series 
                if termo in self._normalizar(serie.nome)]
        
    def filtrar_por_genero(self, termo):
        termo = self._normalizar(termo)
        
        series_filtradas = []
        
        for serie in self.series:
            for genero in serie.generos:
                if termo in self._normalizar(genero):
                    series_filtradas.append(serie)
                    break
                
        return series_filtradas
    
    def filtrar_por_idioma(self, termo):
        termo = self._normalizar(termo)
        
        return [serie for serie in self.series 
                if termo in self._normalizar(serie.idioma)]
        
    def filtrar_por_onde_assistir(self, termo):
        termo = self._normalizar(termo)
                
        series_filtradas = []
                
        for serie in self.series:
            for plataforma in serie.onde_assistir:
                if termo in self._normalizar(plataforma):
                    series_filtradas.append(serie)
                    break
        
        return series_filtradas

    #=========================================================================================#
    
    def exportar_csv(self, caminho):
        with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
            escrever = csv.writer(arquivo)
            cabecalho = ["nome", "idioma", "generos", "duracao_por_episodio", "estreia", "avaliacao", "onde_assistir", "imagem_capa", "sinopse", "assistida", "interesse"]
            escrever.writerow(cabecalho)
                
            for serie in self.series:
                if serie in self.interesses:
                    interesse = 1
                else: 
                    interesse = 0
                        
                assistida = self.assistida[serie]
                    
                dados = [
                    serie.nome,
                    serie.idioma, 
                    serie.generos,
                    serie.duracao_por_episodio,
                    serie.estreia,
                    serie.avaliacao,
                    serie.onde_assistir,
                    serie.imagem_capa,
                    serie.sinopse,
                    assistida,
                    interesse
                ]
                escrever.writerow(dados)
                
    def importar_csv(self, caminho):
        with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
            ler = csv.DictReader(arquivo)
            
            for linha in ler:
                nome = linha["nome"]
                idioma = linha["idioma"]
                generos = ast.literal_eval(linha["generos"])
                duracao_por_episodio = int(linha["duracao_por_episodio"])
                estreia = linha["estreia"]
                avaliacao = float(linha["avaliacao"])
                onde_assistir = ast.literal_eval(linha["onde_assistir"])
                imagem_capa = linha["imagem_capa"]
                sinopse = linha["sinopse"]
                assistida = int(linha.get("assistida", "0"))
                interesse = int(linha.get("interesse", "0"))
                
                serie = Serie(nome, idioma, generos, duracao_por_episodio, estreia, avaliacao, onde_assistir, imagem_capa, sinopse)
                adicionar = self.adicionar_serie(serie)
                
                if adicionar is not False:
                    self.assistida[serie] = assistida
                    if interesse == 1:
                        self.adicionar_interesse(serie)
                    
                    
                    
#=========================================================================================#