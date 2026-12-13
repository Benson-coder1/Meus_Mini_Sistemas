
from tkinter import *
from tkinter import ttk
from PIL import ImageTk, Image
import os

# CONFIGURAÇÕES DA JANELA PRINCIPAL
win = Tk()
win.title("Conversor de Moeda")
win.geometry("300x450")
win.resizable(False, False)

style = ttk.Style(win)
style.theme_use("clam")

# CORES
cor_branca = "#FFFDFD"
cor_verdeEscuro = "#2E6816"

# HEADER FRAME
header_frame = Frame(
    win,
    bg=cor_verdeEscuro,
    width=300,
    height=80
)
header_frame.grid(row=1, column=0)

# LOGO

win.mainloop()
