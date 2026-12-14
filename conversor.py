
from tkinter import *
from tkinter import ttk
from PIL import ImageTk, Image
import os

# CONFIGURAÇÕES DA JANELA PRINCIPAL
win = Tk()
win.title("Conversor de Moeda")
win.geometry("315x400")
win.resizable(False, False)

style = ttk.Style(win)
style.theme_use("clam")

# CORES
cor_branca = "#FFFDFD"
cor_verdeEscuro = "#2E6816"

#-------------------HEADER FRAME--------------------
header_frame = Frame(
    win,
    bg=cor_verdeEscuro,
    width=315,
    height=80
)
header_frame.grid(row=1, column=0)

# LOGO
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
path1=os.path.join(BASE_DIR,"logo_conversor_moeda.png")
img1=Image.open(path1)
img1= img1.resize((50, 50))
img1=ImageTk.PhotoImage(img1)

lbl_titulo_logo =Label(header_frame,image=img1, height=50, width=50, bg=cor_verdeEscuro,compound=LEFT)
lbl_titulo_logo.place(x=6, y=11)

lbl_titulo = Label(header_frame, text="COVERSOR DE MOEDA",bg=cor_verdeEscuro, font=("Ivy 14 bold"), fg=cor_branca)
lbl_titulo.place(x=63,y=25 )

lbl_linha = Label(header_frame,bg="#042330",height=5, width=315)
lbl_linha.place(x=0,y=78)

#------------FRAME OPERAÇÕES-------------------
frame_operacoes = Frame(win, width=315, height=320, bg=cor_branca)
frame_operacoes.grid(row=2, column=0)

lbl_convertido = Label(frame_operacoes, text="R$ 7454.56", font=("Ivy 14"),bg=cor_branca, padx=50, pady=20,relief="solid", highlightcolor=cor_verdeEscuro)
lbl_convertido.place(x=54, y=24)

moedas = ["MZN", "USD", "EUR", "BRL", "AOA","INR"]

#COMBO DE----------------------
lbl_de = Label(frame_operacoes, text="De", font=("Ivy 14"),bg=cor_branca,)
lbl_de.place(x=50, y=115)

combo_de=ttk.Combobox(frame_operacoes, width=8, justify=CENTER )
combo_de.place(x=53, y=145)
combo_de["values"] =moedas

#COMBO PARA----------------------
lbl_para = Label(frame_operacoes, text="Para", font=("Ivy 14"),bg=cor_branca,)
lbl_para.place(x=200, y=115)

combo_para=ttk.Combobox(frame_operacoes, width=8, justify=CENTER )
combo_para.place(x=195, y=145)
combo_para["values"] =moedas


#ENTRY----------------------------
valor=Entry(frame_operacoes, width=19, highlightbackground=cor_verdeEscuro, relief="solid", font=("Ivy 14"))
valor.place(x=53, y=198)
valor.focus_set()

#BOTAO_CONVERTER----------------------------

btn_converter = Button(frame_operacoes, text="Converter", bg=cor_verdeEscuro, fg=cor_branca,relief="sunken",cursor="hand2", font=("Ivy 13"), padx=15, pady=4)
btn_converter.place(x=100, y=250)




win.mainloop()
