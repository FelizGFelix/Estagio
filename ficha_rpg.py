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
        self.classe = ""
        self.habilidade_classe = []
        self.hp = ""
        self.mp = ""
        self.xp = ""
        self.level = ""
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

        self.cursor.execute("CREATE TABLE IF NOT EXISTS ficha_personagem ()")

    def confirmar_cadastro1(self):
        self.nome = self.nome_char_entry.get().upper()
        self.mesa = self.mesa_entry.get().upper()

        print(self.nome, self.mesa)

    def confirmar_classe(self):
        self.classe = self.classe_char_entry.get().upper()
        self.quant_hab_classe_personagem = self.quant_hab_classe_entry.get().upper()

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
        self.forca = self.forca_entry.get()
        self.agilidade = self.agilidade_entry.get()
        self.resistencia = self.resistencia_entry.get()
        self.armadura = self.armadura_entry.get()
        self.pdf = self.pdf_entry.get()
        self.inteligencia = self.inteligencia_entry.get()

        print(self.forca, self.agilidade, self.resistencia, self.armadura, self.pdf, self.inteligencia)
        return True

class TelaLogin(ctk.CTk, PersonagemEBackEnd):
    def __init__(self):
        super().__init__()
        self.entries_ui = []
        self.config_mainjanela()
        self.total_habilidades = 0
        self.habilidade_atual = 0
        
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
        tag = f"btn_{texto}"  # tag única para cada botão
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
            self.limpar_janela()
            self.texto_contorno(self.cx, 80, "INFORMAÇÕES BÁSICAS REGISTRADAS\nPROSSIGA COM A CRIAÇÃO DA FICHA:", ("Uncial Antiqua", 45))

            self.classe_char_entry = self.criar_entry(self.cx, self.cy - 150, "CLASSE do seu PERSONAGEM: ", largura=700, altura=70, fonte=("Century Gothic", 28))
            self.quant_hab_classe_entry = self.criar_entry(self.cx, self.cy - 60, "QUANTIDADE de HABILIDADES DE CLASSE do seu PERSONAGEM: ", largura=1000, altura=70, fonte=("Century Gothic", 28))

            self.criar_botao(self.cx, self.cy + 90, "PROSSEGUIR", self.proxima_etapa)

        self.btn_confirm1 = self.criar_botao(self.cx, self.cy + 110, "CONFIRMAR", confirmar)

    def proxima_etapa(self):
        if not (self.classe_char_entry.get().strip() and self.quant_hab_classe_entry.get().strip()):
            return

        self.confirmar_classe()

        try:
            self.total_habilidades = int(self.quant_hab_classe_personagem)
        except ValueError:
            return

        if self.total_habilidades <= 0:
            self.limpar_janela()
            return

        self.habilidade_classe = []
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
            self.tela_vantagens()
    
    def tela_vantagens(self):
        pass

    def ver_ficha(self):
        self.limpar_janela()

if __name__ == "__main__":
    app = TelaLogin()
    app.mainloop()