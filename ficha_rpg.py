import os
import PIL.Image
import customtkinter as ctk
import PIL
import tkinter as tk
from PIL import ImageTk
import pymysql
from dotenv import load_dotenv
import json

load_dotenv()

con = os.getenv("SENHA")

conexao = pymysql.connect(
    host = "localhost",
    database = "3DeT_CORRECT",
    user = "LAIN_FELIX",
    password = con
)

def limpar():
    command = 'cls' if os.name == 'nt' else 'clear'
    os.system(command)

pasta = os.path.dirname(os.path.abspath(__file__))
imagem = os.path.join(pasta, "3d&t.jpg")

class PersonagemEBackEnd():
    def __init__(self):
        self.nome = ""
        self.mesa = ""
        self.raca = ""
        self.habilidade_raca = []
        self.classe = ""
        self.habilidade_classe = []
        self.hp = ""
        self.mp = ""
        self.forca = ""
        self.agilidade = ""
        self.resistencia = ""
        self.armadura = ""
        self.pdf = ""
        self.inteligencia = ""
        self.vantagens = []
        self.desvantagens = []
        self.pericias = []
        self.itens = []
        self.ficha = {}

    def banco_dados(self):
        self.cursor = conexao.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS ficha_personagem (
                Nome VARCHAR(100) PRIMARY KEY,
                Mesa VARCHAR(100),
                Raca VARCHAR(100),
                HabilidadeRaca JSON,
                Classe VARCHAR(100),
                HabilidadeClasse JSON,
                HP INT,
                MP INT,
                Forca INT,
                Agilidade INT,
                Resistencia INT,
                Armadura INT,
                PDF INT,
                Inteligencia INT,
                Vantagens JSON,
                Desvantagens JSON,
                Pericias JSON,
                Itens JSON
            )
        """)

    def confirmar_cadastro1(self):
        self.nome = self.nome_char_entry.get().strip().upper()
        self.mesa = self.mesa_entry.get().strip().upper()

        print(self.nome, self.mesa)

    def confirmar_raca(self):
        self.raca = self.raca_char_entry.get().upper()
        self.quant_hab_raca_personagem = self.quant_hab_raca_entry.get()

        print(self.raca, self.quant_hab_raca_personagem)

    def habilidades_raca_registrar(self):
        nome = self.nome_habilidade_raca.get().strip().upper()
        descricao = self.oque_faz_habilidade_raca.get().strip()

        if not (nome and descricao):
            return False

        self.habilidade_raca.append({nome: descricao})

        print(self.habilidade_raca)
        return True

    def confirmar_classe(self):
        self.classe = self.classe_char_entry.get().upper()
        self.quant_hab_classe_personagem = self.quant_hab_classe_entry.get()

        print(self.classe, self.quant_hab_classe_personagem)

    def habilidades_classe_registrar(self):
        nome = self.nome_habilidade.get().strip().upper()
        descricao = self.oque_faz_habilidade.get().strip()

        if not (nome and descricao):
            return False

        self.habilidade_classe.append({nome : descricao})

        print(self.habilidade_classe)
        return True
    
    def status_registrar(self):
        try:
            self.forca = int(self.forca_entry.get())
            self.agilidade = int(self.agilidade_entry.get())
            self.resistencia = int(self.resistencia_entry.get())
            self.armadura = int(self.armadura_entry.get())
            self.pdf = int(self.pdf_entry.get())
            self.inteligencia = int(self.inteligencia_entry.get())
        except ValueError:
            return False

        print(self.forca, self.agilidade, self.resistencia, self.armadura, self.pdf, self.inteligencia)
        return True
    
    def confirmar_quant_vantagens(self):
        self.quant_vantagens_personagem = self.quant_hab_vantagens_entry.get()

    def vantagens_registrar(self):
        nome = self.nome_vantagem.get().strip().upper()
        descricao = self.oque_faz_vantagem.get().strip()

        if not (nome and descricao):
            return False

        self.vantagens.append({nome: descricao})

        print(self.vantagens)
        return True
    
    def confirmar_quant_desvantagens(self):
        self.quant_desvantagens_personagem = self.quant_desvantagens_entry.get()

    def desvantagens_registrar(self):
        nome = self.nome_desvantagem.get().strip().upper()
        descricao = self.oque_faz_desvantagem.get().strip()

        if not (nome and descricao):
            return False

        self.desvantagens.append({nome: descricao})

        print(self.desvantagens)
        return True

    def confirmar_quant_pericias(self):
        self.quant_pericias_personagem = self.quant_pericias_entry.get()

    def pericias_registrar(self):
        nome = self.nome_pericia.get().strip().upper()

        if not nome:
            return False

        self.pericias.append(nome)

        print(self.pericias)
        return True

    def confirmar_quant_itens(self):
        self.quant_itens_personagem = self.quant_itens_entry.get()

    def itens_registrar(self):
        nome = self.nome_item.get().strip().upper()
        descricao = self.oque_faz_item.get().strip()

        if not (nome and descricao):
            return False

        self.itens.append({nome: descricao})

        print(self.itens)
        return True
    
    def ficha_gerada(self):

        self.hp = 5 * self.resistencia

        if self.hp == 0:
            self.hp = 1

        self.mp = 5 * self.inteligencia

        if self.mp == 0:
            self.mp = 1

        self.ficha = {
            "Nome" : self.nome,
            "Mesa" : self.mesa,
            "Raça" : self.raca,
            "Habilidades de raça" : self.habilidade_raca,
            "Classe" : self.classe,
            "Habilidade de classe" : self.habilidade_classe,
            "HP" : self.hp,
            "MP" : self.mp,
            "Força" : self.forca,
            "Agilidade" : self.agilidade,
            "Resistência" : self.resistencia,
            "Armadura" : self.armadura,
            "PDF" : self.pdf,
            "Inteligência" : self.inteligencia,
            "Vantagens" : self.vantagens,
            "Desvantagens" : self.desvantagens,
            "Pericias" : self.pericias,
            "Items" : self.itens
        }

        for i, y in self.ficha.items():
            print(i, ":", y)

        sql = """
            INSERT INTO ficha_personagem
            (Nome, Mesa, Raca, HabilidadeRaca, Classe, HabilidadeClasse,
            HP, MP, Forca, Agilidade, Resistencia, Armadura, PDF, Inteligencia,
            Vantagens, Desvantagens, Pericias, Itens)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        valores = (
            self.nome,
            self.mesa,
            self.raca,
            json.dumps(self.habilidade_raca, ensure_ascii=False),
            self.classe,
            json.dumps(self.habilidade_classe, ensure_ascii=False),
            self.hp,
            self.mp,
            self.forca,
            self.agilidade,
            self.resistencia,
            self.armadura,
            self.pdf,
            self.inteligencia,
            json.dumps(self.vantagens, ensure_ascii=False),
            json.dumps(self.desvantagens, ensure_ascii=False),
            json.dumps(self.pericias, ensure_ascii=False),
            json.dumps(self.itens, ensure_ascii=False),
        )

        self.cursor.execute(sql, valores)
        conexao.commit()

        self.cursor.execute("SELECT * FROM ficha_personagem WHERE Nome = %s", (self.nome,))
        linha = self.cursor.fetchone()

        pericias = json.loads(linha[16])

    def carregar_ficha(self, nome):
        self.cursor.execute("SELECT * FROM ficha_personagem WHERE Nome = %s", (nome,))
        linha = self.cursor.fetchone()

        if linha is None:
            return None

        def lista(valor):
            if isinstance(valor, (str, bytes)):
                return json.loads(valor)
            return valor if valor is not None else []

        return {
            "Nome": linha[0],
            "Mesa": linha[1],
            "Raça": linha[2],
            "Habilidades de raça": lista(linha[3]),
            "Classe": linha[4],
            "Habilidade de classe": lista(linha[5]),
            "HP": linha[6],
            "MP": linha[7],
            "Força": linha[8],
            "Agilidade": linha[9],
            "Resistência": linha[10],
            "Armadura": linha[11],
            "PDF": linha[12],
            "Inteligência": linha[13],
            "Vantagens": lista(linha[14]),
            "Desvantagens": lista(linha[15]),
            "Pericias": lista(linha[16]),
            "Items": lista(linha[17]),
        }

    def salvar_ficha_arquivo(self, ficha):
        pasta_fichas = os.path.join(pasta, "fichas")
        os.makedirs(pasta_fichas, exist_ok=True)

        nome_seguro = "".join(c for c in ficha["Nome"] if c.isalnum() or c in " _-").strip()
        caminho = os.path.join(pasta_fichas, f"{nome_seguro}.json")

        with open(caminho, "w", encoding="utf-8") as arq:
            json.dump(ficha, arq, ensure_ascii=False, indent=4)

        return caminho

class TelaLogin(ctk.CTk, PersonagemEBackEnd):
    def __init__(self):
        super().__init__()
        PersonagemEBackEnd.__init__(self)
        self.banco_dados()

        self.entries_ui = []
        self.config_mainjanela()
        self.total_habilidades = 0
        self.habilidade_atual = 0
        self.total_vantagens = 0
        self.vantagem_atual = 0
        self.total_habilidades_raca = 0
        self.habilidade_raca_atual = 0
        self.total_desvantagens = 0
        self.desvantagem_atual = 0
        self.total_pericias = 0
        self.pericias_atual = 0
        self.total_itens = 0
        self.item_atual = 0
        self.tela_principal()
        self.entries_ui = []
        
    def config_mainjanela(self):
        self.title("SISTEMA DE FICHA DO 3D&T")

        image = PIL.Image.open(imagem)
        background_image = ctk.CTkImage(light_image=image, size=image.size)
        self.lb_bg = ctk.CTkLabel(self, image=background_image, text="")
        self.lb_bg.place(x=0, y=0)
        self.geometry(f"{image.width}x{image.height}")

        image = PIL.Image.open(imagem)
        self.bg_photo = ImageTk.PhotoImage(image)
        self.geometry(f"{image.width}x{image.height}")


        self.canvas = tk.Canvas(self, width=image.width, height=image.height, highlightthickness=0, bd=0)
        self.canvas.place(x=0, y=0)
        self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        self.cx = image.width // 2
        self.cy = image.height // 2

        self.texto_contorno(self.cx, 80, "SISTEMA PARA FICHAS DO 3D&T", ("Uncial Antiqua", 60))

        self.btn_rect = self.canvas.create_rectangle(self.cx - 100, self.cy - 35, self.cx + 100, self.cy + 35, fill="#3a6ea5", outline="", tags=("ui", "btn"))

        self.texto_contorno(self.cx, self.cy, "INICIAR", ("Uncial Antiqua", 25), espessura=2, tags=("ui", "btn"))

        self.canvas.tag_bind("btn", "<Button-1>", lambda e: self.tela_principal())
        self.canvas.tag_bind("btn", "<Enter>", lambda e: self.canvas.itemconfig(self.btn_rect, fill="#2f5a87"))
        self.canvas.tag_bind("btn", "<Leave>", lambda e: self.canvas.itemconfig(self.btn_rect, fill="#3a6ea5"))

    def texto_contorno(self, x, y, texto, fonte, cor="white", cor_contorno="black", espessura=3, tags="ui"):
        for dx in range(-espessura, espessura + 1):
            for dy in range(-espessura, espessura + 1):
                if dx != 0 or dy != 0:
                    self.canvas.create_text(x + dx, y + dy, text=texto, font=fonte, fill=cor_contorno, tags=tags)

        return self.canvas.create_text(x, y, text=texto, font=fonte, fill=cor, tags=tags)
    
    def limpar_janela(self):
        self.canvas.delete("ui")
        for entry in self.entries_ui:
            entry.destroy()
        self.entries_ui.clear()

    def criar_entry(self, x, y, placeholder, largura=300, altura=40, fonte=("Century Gothic", 16)):
        entry = ctk.CTkEntry(
            self.canvas,
            width=largura,
            height=altura,
            placeholder_text=placeholder,
            font=fonte,
            border_color="#3a6ea5",
        )
        self.canvas.create_window(x, y, window=entry, tags=("ui",))
        self.entries_ui.append(entry)
        return entry

    def criar_botao(self, x, y, texto, comando, largura=200, altura=70):
        tag = f"btn_{texto}" 
        rect = self.canvas.create_rectangle(
            x - largura // 2, y - altura // 2,
            x + largura // 2, y + altura // 2,
            fill="#3a6ea5", outline="", tags=("ui", tag)
        )
        self.texto_contorno(x, y, texto, ("Uncial Antiqua", 25), espessura=2, tags=("ui", tag))

        self.canvas.tag_bind(tag, "<Button-1>", lambda e: comando())
        self.canvas.tag_bind(tag, "<Enter>", lambda e: self.canvas.itemconfig(rect, fill="#2f5a87"))
        self.canvas.tag_bind(tag, "<Leave>", lambda e: self.canvas.itemconfig(rect, fill="#3a6ea5"))
        return rect

    def tela_principal(self):
        self.limpar_janela()
        self.texto_contorno(self.cx, 80, "CRIAR UMA NOVA FICHA", ("Uncial Antiqua", 60))

        self.btn_criar = self.criar_botao(self.cx, self.cy - 150, "Nova Ficha", self.criar_ficha)

        self.texto_contorno(self.cx, self.cy - 10, "ESCOLHER FICHA JÁ CRIADA", ("Uncial Antiqua", 60))

        self.btn_ver = self.criar_botao(self.cx, self.cy + 110, "Ver Fichas", self.ver_ficha)

    def criar_ficha(self):
        self.limpar_janela()
        self.texto_contorno(self.cx, 80, "PARA CRIAR A FICHA, PRIMEIRO DIGITE AS \nINFORMAÇÕES BÁSICAS DO SEU PERSONAGEM:", ("Uncial Antiqua", 45))

        self.nome_char_entry = self.criar_entry(self.cx, self.cy - 80, "NOME do seu PERSONAGEM: ",largura=700, altura=70, fonte=("Century Gothic", 28))
        self.mesa_entry = self.criar_entry(self.cx, self.cy + 20, "NOME da MESA: ",largura=700, altura=70, fonte=("Century Gothic", 28))

        def confirmar():
            if not (self.nome_char_entry.get().strip() and self.mesa_entry.get().strip()):
                return
            self.confirmar_cadastro1()
            self.tela_raca()

        self.btn_confirm1 = self.criar_botao(self.cx, self.cy + 110, "CONFIRMAR", confirmar)

    def tela_raca(self):
        self.limpar_janela()
        self.texto_contorno(self.cx, 80, "INFORMAÇÕES BÁSICAS REGISTRADAS\nAGORA ESCOLHA A RAÇA:", ("Uncial Antiqua", 45))

        self.raca_char_entry = self.criar_entry(self.cx, self.cy - 150, "RAÇA do seu PERSONAGEM: ", largura=700, altura=70, fonte=("Century Gothic", 28))
        self.quant_hab_raca_entry = self.criar_entry(self.cx, self.cy - 60, "QUANTIDADE de HABILIDADES DE RAÇA do seu PERSONAGEM: ", largura=1000, altura=70, fonte=("Century Gothic", 28))

        self.criar_botao(self.cx, self.cy + 90, "PROSSEGUIR", self.proxima_etapa_raca)

    def proxima_etapa_raca(self):
        if not (self.raca_char_entry.get().strip() and self.quant_hab_raca_entry.get().strip()):
            return

        self.confirmar_raca()

        try:
            self.total_habilidades_raca = int(self.quant_hab_raca_personagem)
        except ValueError:
            return

        self.habilidade_raca = []
        if self.total_habilidades_raca <= 0:
            self.tela_classe()
            return

        self.habilidade_raca_atual = 1
        self.tela_habilidade_raca()

    def tela_habilidade_raca(self):
        self.limpar_janela()
        self.texto_contorno(
            self.cx, 80,
            f"HABILIDADE DE RAÇA:",
            ("Uncial Antiqua", 45)
        )

        self.nome_habilidade_raca = self.criar_entry(self.cx, self.cy - 150, "Nome da Habilidade de Raça: ", largura=700, altura=70, fonte=("Century Gothic", 28))
        self.oque_faz_habilidade_raca = self.criar_entry(self.cx, self.cy - 60, "O que ela faz: ", largura=1000, altura=70, fonte=("Century Gothic", 28))

        self.criar_botao(self.cx, self.cy + 90, "CONFIRMAR", self.confirmar_habilidade_raca)

    def confirmar_habilidade_raca(self):
        if not self.habilidades_raca_registrar():
            return

        if self.habilidade_raca_atual < self.total_habilidades_raca:
            self.habilidade_raca_atual += 1
            self.tela_habilidade_raca()
        else:
            self.tela_classe()

    def tela_classe(self):
        self.limpar_janela()
        self.texto_contorno(self.cx, 80, "RAÇA REGISTRADA\nPROSSIGA COM A CLASSE:", ("Uncial Antiqua", 45))

        self.classe_char_entry = self.criar_entry(self.cx, self.cy - 150, "CLASSE do seu PERSONAGEM: ", largura=700, altura=70, fonte=("Century Gothic", 28))
        self.quant_hab_classe_entry = self.criar_entry(self.cx, self.cy - 60, "QUANTIDADE de HABILIDADES DE CLASSE do seu PERSONAGEM: ", largura=1000, altura=70, fonte=("Century Gothic", 28))

        self.criar_botao(self.cx, self.cy + 90, "PROSSEGUIR", self.proxima_etapa)

    def proxima_etapa(self):
        if not (self.classe_char_entry.get().strip() and self.quant_hab_classe_entry.get().strip()):
            return

        self.confirmar_classe()

        try:
            self.total_habilidades = int(self.quant_hab_classe_personagem)
        except ValueError:
            return

        self.habilidade_classe = []

        if self.total_habilidades <= 0:
            self.limpar_janela()
            self.registrar_status()
            return

        self.habilidade_atual = 1
        self.tela_habilidade()

    def tela_habilidade(self):
        self.limpar_janela()
        self.texto_contorno(
            self.cx, 80,
            f"HABILIDADE DE CLASSE:",
            ("Uncial Antiqua", 45)
        )

        self.nome_habilidade = self.criar_entry(self.cx, self.cy - 150, "Nome da Habilidade de Classe: ", largura=700, altura=70, fonte=("Century Gothic", 28))
        self.oque_faz_habilidade = self.criar_entry(self.cx, self.cy - 60, "O que ela faz: ", largura=1000, altura=70, fonte=("Century Gothic", 28))

        self.criar_botao(self.cx, self.cy + 90, "CONFIRMAR", self.confirmar_habilidade)

    def registrar_status(self):
        self.forca_entry = self.criar_entry(self.cx, self.cy - 280, "Força do personagem: ", largura=700, altura=40, fonte=("Century Gothic", 28))
        
        self.agilidade_entry =  self.criar_entry(self.cx, self.cy - 210, "Agilidade do persongem: ", largura=700, altura=40, fonte=("Century Gothic", 28))

        self.resistencia_entry = self.criar_entry(self.cx, self.cy - 140, "Resistencia do persongem: ", largura=700, altura=40, fonte=("Century Gothic", 28))

        self.armadura_entry = self.criar_entry(self.cx, self.cy - 70, "Armadura do persongem: ", largura=700, altura=40, fonte=("Century Gothic", 28))

        self.pdf_entry = self.criar_entry(self.cx, self.cy - 0, "PDF do persongem: ", largura=700, altura=40, fonte=("Century Gothic", 28))

        self.inteligencia_entry = self.criar_entry(self.cx, self.cy + 70, "Inteligência do persongem: ", largura=700, altura=40, fonte=("Century Gothic", 28))

        self.criar_botao(self.cx, self.cy + 140, "CONFIRMAR", self.confirmar_status)

    def confirmar_habilidade(self):
        if not self.habilidades_classe_registrar():
            return

        if self.habilidade_atual < self.total_habilidades:
            self.habilidade_atual += 1
            self.tela_habilidade()    
        else:
            self.limpar_janela()
            self.registrar_status()

    def confirmar_status(self):
        if not self.status_registrar():
            return
        
        else:
            self.limpar_janela()
            self.tela_quantidade_vantagens()
    
    def tela_quantidade_vantagens(self):
        self.texto_contorno(self.cx, 80, "VANTAGENS DO PERSONAGEM", ("Uncial Antiqua", 45))

        self.quant_hab_vantagens_entry = self.criar_entry(
            self.cx, self.cy - 60, "QUANTIDADE de VANTAGENS do seu PERSONAGEM: ",
            largura=700, altura=70, fonte=("Century Gothic", 28)
        )

        self.criar_botao(self.cx, self.cy + 140, "CONFIRMAR", self.proxima_etapa_vantagens)

    def proxima_etapa_vantagens(self):
        if not self.quant_hab_vantagens_entry.get().strip():
            return

        self.confirmar_quant_vantagens()

        try:
            self.total_vantagens = int(self.quant_vantagens_personagem)
        except ValueError:
            return

        self.vantagens = []

        if self.total_vantagens <= 0:
            self.tela_quantidade_desvantagens()
            return

        self.vantagem_atual = 1
        self.tela_vantagem()

    def tela_vantagem(self):
        self.limpar_janela()
        self.texto_contorno(
            self.cx, 80,
            f"VANTAGEM:",
            ("Uncial Antiqua", 45)
        )

        self.nome_vantagem = self.criar_entry(self.cx, self.cy - 150, "Nome da Vantagem: ", largura=700, altura=70, fonte=("Century Gothic", 28))
        self.oque_faz_vantagem = self.criar_entry(self.cx, self.cy - 60, "O que ela faz: ", largura=1000, altura=70, fonte=("Century Gothic", 28))

        self.criar_botao(self.cx, self.cy + 90, "CONFIRMAR", self.confirmar_vantagem)

    def confirmar_vantagem(self):
        if not self.vantagens_registrar():
            return

        if self.vantagem_atual < self.total_vantagens:
            self.vantagem_atual += 1
            self.tela_vantagem()
        else:
            self.tela_quantidade_desvantagens()
    
    def tela_quantidade_desvantagens(self):
        self.limpar_janela()
        self.texto_contorno(self.cx, 80, "DESVANTAGENS DO PERSONAGEM", ("Uncial Antiqua", 45))

        self.quant_desvantagens_entry = self.criar_entry(
            self.cx, self.cy - 60, "QUANTIDADE de DESVANTAGENS do seu PERSONAGEM: ",
            largura=700, altura=70, fonte=("Century Gothic", 28)
        )

        self.criar_botao(self.cx, self.cy + 140, "CONFIRMAR", self.proxima_etapa_desvantagens)

    def proxima_etapa_desvantagens(self):
        if not self.quant_desvantagens_entry.get().strip():
            return

        self.confirmar_quant_desvantagens()

        try:
            self.total_desvantagens = int(self.quant_desvantagens_personagem)
        except ValueError:
            return

        self.desvantagens = []

        if self.total_desvantagens <= 0:
            self.tela_quantidade_pericias()
            return

        self.desvantagem_atual = 1
        self.tela_desvantagem()

    def tela_desvantagem(self):
        self.limpar_janela()
        self.texto_contorno(
            self.cx, 80,
            f"DESVANTAGEM:",
            ("Uncial Antiqua", 45)
        )

        self.nome_desvantagem = self.criar_entry(self.cx, self.cy - 150, "Nome da Desvantagem: ", largura=700, altura=70, fonte=("Century Gothic", 28))
        self.oque_faz_desvantagem = self.criar_entry(self.cx, self.cy - 60, "O que ela faz: ", largura=1000, altura=70, fonte=("Century Gothic", 28))

        self.criar_botao(self.cx, self.cy + 90, "CONFIRMAR", self.confirmar_desvantagem)

    def confirmar_desvantagem(self):
        if not self.desvantagens_registrar():
            return

        if self.desvantagem_atual < self.total_desvantagens:
            self.desvantagem_atual += 1
            self.tela_desvantagem()
        else:
            self.tela_quantidade_pericias()

    def tela_quantidade_pericias(self):
        self.limpar_janela()
        self.texto_contorno(self.cx, 80, "PERÍCIAS DO PERSONAGEM", ("Uncial Antiqua", 45))

        self.quant_pericias_entry = self.criar_entry(
            self.cx, self.cy - 60, "QUANTIDADE de PERÍCIAS do seu PERSONAGEM: ",
            largura=700, altura=70, fonte=("Century Gothic", 28)
        )

        self.criar_botao(self.cx, self.cy + 140, "CONFIRMAR", self.proxima_etapa_pericias)

    def proxima_etapa_pericias(self):
        if not self.quant_pericias_entry.get().strip():
            return

        self.confirmar_quant_pericias()

        try:
            self.total_pericias = int(self.quant_pericias_personagem)
        except ValueError:
            return

        self.pericias = []

        if self.total_pericias <= 0:
            self.tela_quantidade_itens()
            return

        self.pericias_atual = 1
        self.tela_pericia()

    def tela_pericia(self):
        self.limpar_janela()
        self.texto_contorno(
            self.cx, 80,
            f"PERÍCIA:",
            ("Uncial Antiqua", 45)
        )

        self.nome_pericia = self.criar_entry(self.cx, self.cy - 150, "Nome da Perícia: ", largura=700, altura=70, fonte=("Century Gothic", 28))

        self.criar_botao(self.cx, self.cy + 90, "CONFIRMAR", self.confirmar_pericia)

    def confirmar_pericia(self):
        if not self.pericias_registrar():
            return

        if self.pericias_atual < self.total_pericias:
            self.pericias_atual += 1
            self.tela_pericia()
        else:
            self.tela_quantidade_itens()

    def tela_quantidade_itens(self):
        self.limpar_janela()
        self.texto_contorno(self.cx, 80, "ITENS DO PERSONAGEM", ("Uncial Antiqua", 45))

        self.quant_itens_entry = self.criar_entry(
            self.cx, self.cy - 60, "QUANTIDADE de ITENS do seu PERSONAGEM: ",
            largura=700, altura=70, fonte=("Century Gothic", 28)
        )

        self.criar_botao(self.cx, self.cy + 140, "CONFIRMAR", self.proxima_etapa_itens)

    def proxima_etapa_itens(self):
        if not self.quant_itens_entry.get().strip():
            return

        self.confirmar_quant_itens()

        try:
            self.total_itens = int(self.quant_itens_personagem)
        except ValueError:
            return

        self.itens = []

        if self.total_itens <= 0:
            self.tela_final()
            return

        self.item_atual = 1
        self.tela_item()

    def tela_item(self):
        self.limpar_janela()
        self.texto_contorno(
            self.cx, 80,
            f"ITEMs:",
            ("Uncial Antiqua", 45)
        )

        self.nome_item = self.criar_entry(self.cx, self.cy - 150, "Nome do Item: ", largura=700, altura=70, fonte=("Century Gothic", 28))
        self.oque_faz_item = self.criar_entry(self.cx, self.cy - 60, "O que ele faz: ", largura=1000, altura=70, fonte=("Century Gothic", 28))

        self.criar_botao(self.cx, self.cy + 90, "CONFIRMAR", self.confirmar_item)

    def confirmar_item(self):
        if not self.itens_registrar():
            return

        if self.item_atual < self.total_itens:
            self.item_atual += 1
            self.tela_item()
        else:
            self.tela_final()

    def tela_final(self):
        self.limpar_janela()
        self.texto_contorno(self.cx, 80, "FICHA CRIADA!", ("Uncial Antiqua", 60))
        self.criar_botao(self.cx, self.cy + 90, "VOLTAR", self.voltar_ao_inicio)
        self.ficha_gerada()

    def voltar_ao_inicio(self):
        PersonagemEBackEnd.__init__(self)
        self.tela_principal()

    def ver_ficha(self):
        self.limpar_janela()
        self.texto_contorno(self.cx, 80, "BUSCAR FICHA", ("Uncial Antiqua", 60))

        self.busca_entry = self.criar_entry(
            self.cx, self.cy - 60, "NOME do PERSONAGEM: ",
            largura=700, altura=70, fonte=("Century Gothic", 28)
        )

        self.criar_botao(self.cx, self.cy + 60, "BUSCAR", self.buscar_ficha)
        self.criar_botao(self.cx, self.cy + 160, "VOLTAR", self.tela_principal)

    def buscar_ficha(self):
        nome = self.busca_entry.get().strip().upper()
        if not nome:
            return

        self.canvas.delete("msg")

        ficha = self.carregar_ficha(nome)

        if ficha is None:
            texto = "FICHA NÃO ENCONTRADA"
        else:
            caminho = self.salvar_ficha_arquivo(ficha)
            texto = f"FICHA SALVA EM:\n{caminho}"

        self.texto_contorno(self.cx, self.cy + 260, texto, ("Uncial Antiqua", 25), tags=("ui", "msg"))

if __name__ == "__main__":
    app = TelaLogin()
    app.mainloop()