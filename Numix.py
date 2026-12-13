from tkinter import *
from PIL import ImageTk, Image
from random import randint
from tkinter import messagebox
import os

preto="#282626"
branco="#FFFFFF"
win=Tk()
win.title("Numix - Jogo")
win.resizable(False,False)

win.geometry("325x310")

#-------------------------Frame Header----------------------------
header=Frame(win,width=340,height=60,bg=preto)
header.grid(row=0, column=0)

BASE_DIR=os.path.dirname(os.path.abspath(__file__))

#Maniulando logo_titulo
caminho1=os.path.join(BASE_DIR,"logo_titulo.png")
img=Image.open(caminho1)
img= img.resize((50,50))
#convertendo a imagem para o tkinter
img=ImageTk.PhotoImage(img)

#logo do Titulo
lbl_logo = Label(header,image=img,height=60,compound=LEFT,bg=preto)
lbl_logo.place(x=5,y=-5)
#Ttulo
lbl_titulo = Label(header, text="ADVINHE O NÚMERO", fg="green",font=("Ivy, 14 bold"),bg=preto, padx=0, pady=0)
lbl_titulo.place(x= 65, y=15)
#linha
lbl_linha = Label(header,width=340,height=5,bg="green")
lbl_linha.place(x=0, y=58)
#Compound - define a posicao da imagem em relacao ao container da label


#-------------------------Frame Jogo----------------------------

frame_jogo=Frame(win,width=340,height=470,bg="white")
frame_jogo.grid(row=1, column=0)
#imagem de alvo

frame_info=Frame(frame_jogo,width=340,height=120,bg="WHITE",)
frame_info.grid(row=3, column=0)


lbl_titulo2 = Label(frame_info, text="Escolha um número entre 1 e 50."
,fg="black", font=("Ivy, 10 bold"),bg="WHITE",)
lbl_titulo2.place(x= 5, y=10)

lbl_entry= Label(frame_jogo,
text="Digite o valor:", font=("Arial 10"),bg="white")
lbl_entry.place(x=5, y=40)

var=0
entry=Entry(frame_jogo, width=10, font=("Arial 14"),textvariable=var, highlightthickness=1, highlightcolor="green")
entry.place(x=6, y=65, )
entry.focus_set()


lbl_linha = Label(frame_jogo,width=340,height=5,bg="green")
lbl_linha.place(x=0, y=119)


#-----------------------Frame Feedback-----------------------

frame_feedback=Frame(win,width=340,height=130,bg="white")
frame_feedback.grid(row=2, column=0)


lbl_titulo2 = Label(frame_feedback, text="FEEDBACK:"
,fg="black", font=("Ivy, 10 bold"),bg="WHITE",)
lbl_titulo2.place(x= 5, y=10)

#----------------Muito Alto-----------------------
caminho2 = os.path.join(BASE_DIR,"up-arrow.png" )

feedback_cima = Image.open(caminho2)
feedback_cima=feedback_cima.resize((25,25))
feedback_cima=ImageTk.PhotoImage(feedback_cima)

lbl_cima = Label(frame_feedback,image=feedback_cima, bg="white")
lbl_cima.place_forget()

#----------------Muito certo -----------------------
caminho3 = os.path.join(BASE_DIR,"check-square.png")

feedback_certo = Image.open(caminho3)
feedback_certo=feedback_certo.resize((25,25))
feedback_certo=ImageTk.PhotoImage(feedback_certo)

lbl_certo = Label(frame_feedback,image=feedback_certo, bg="white")
lbl_certo.place_forget()

#----------------Muito Baixo-----------------------
caminho4 =os.path.join(BASE_DIR,"down-arrow.png")
feedback_baixo = Image.open(caminho4)
feedback_baixo=feedback_baixo.resize((25,25))
feedback_baixo=ImageTk.PhotoImage(feedback_baixo)

lbl_baixo = Label(frame_feedback,image=feedback_baixo, bg="white")
lbl_baixo.place_forget()


#----------------Erro usuario-----------------------

caminho5=os.path.join(BASE_DIR,"error.png")
feedback_erro = Image.open(caminho5)
feedback_erro=feedback_erro.resize((25,25))
feedback_erro=ImageTk.PhotoImage(feedback_erro)

lbl_erro = Label(frame_feedback,image=feedback_erro, bg="white")
lbl_erro.place_forget()


#---------------Intervalo digitado invalido----------------
caminho6=os.path.join(BASE_DIR,"error-circle.png")
feedback_erro2 = Image.open(caminho6)
feedback_erro2=feedback_erro2.resize((25,25))
feedback_erro2=ImageTk.PhotoImage(feedback_erro2)

lbl_erro2 = Label(frame_feedback,image=feedback_erro2, bg="white")
lbl_erro2.place_forget()

#------------Funcoes---------------------

t=4
comp = randint(1, 50)

def tentar():
    global t
    global comp
    meu_valor=entry.get()
    
    if meu_valor !="":
        meu_valor=int(meu_valor)
       
        if meu_valor > 50:
            lbl_feedback["text"]="Tente um valor entre 1 e 50"
            lbl_erro2.place(x=5, y=35)
            lbl_erro.place_forget()
            lbl_certo.place_forget()
            lbl_cima.place_forget()
            lbl_baixo.place_forget()          


        if meu_valor==comp:
            lbl_certo.place(x=5, y=35)
            lbl_baixo.place_forget()
            lbl_erro.place_forget()
            lbl_erro2.place_forget()
            lbl_cima.place_forget()
            lbl_feedback["text"]="Acertou"
            resposta = messagebox.askyesno("Confirmação", "Parabéns você Acertou.\nDeseja Continuar?")

            if resposta:
                        t=4
                        lbl_restantes["text"] =f"{t} tentativas restantes"
                        lbl_feedback["text"]="Desta Vez veremos!"
                        lbl_certo.place_forget()
                        comp = randint(1, 50)
                        lbl_erro2.place_forget()
                        lbl_cima.place_forget()
                        lbl_erro.place_forget()
                        lbl_baixo.place_forget()
                        entry.delete(0,END)
                        
                    
            else:
                        win.destroy()

           
                    

        elif comp  > meu_valor:
                        lbl_feedback["text"]="Tente um valor mais alto"
                        lbl_cima.place(x=5, y=35)
                        lbl_erro.place_forget()
                        lbl_erro2.place_forget()
                        lbl_baixo.place_forget()
                        lbl_certo.place_forget()
                        t =t-1
                        lbl_restantes["text"] =f"{t} tentativas restantes"

        elif comp < meu_valor and meu_valor <=50 :
                        lbl_feedback["text"]="Tente um valor mais baixo"
                        lbl_baixo.place(x=5, y=35)
                        lbl_certo.place_forget()
                        lbl_cima.place_forget()
                        lbl_erro.place_forget()
                        lbl_erro2.place_forget()
                        t =t-1
                        lbl_restantes["text"] =f"{t} tentativas restantes"
                        
                    
       

        if t ==0:
                    resposta=messagebox.askyesno("Confirmação", f"Você Perdeu! O Número era {comp}. \n         Deseja Continuar?")

                    if resposta:
                        t=4
                        lbl_restantes["text"] =f"{t} tentativas restantes"
                        lbl_feedback["text"]="Tente Novamente!"
                        comp = randint(1, 50)
                        lbl_certo.place_forget()
                        lbl_cima.place_forget()
                        lbl_erro.place_forget()
                        lbl_erro2.place_forget()
                        lbl_baixo.place_forget()
                        entry.delete(0,END)
                        
                    
                    else:
                        win.destroy()

                
    
               

    if meu_valor =="":
            
        lbl_feedback["text"]="Insira um valor"
        lbl_certo.place_forget()
        lbl_erro.place(x=5, y=35)
        lbl_cima.place_forget()
        lbl_erro2.place_forget()
        lbl_baixo.place_forget()


lbl_restantes = Label(frame_feedback,text=f"{t} tentativas restantes", bg="white", padx=3,pady=3, highlightbackground="green",highlightthickness=1)
lbl_restantes.place(x=105, y=65)

lbl_feedback = Label(frame_feedback,text="", bg="white")
lbl_feedback.place(x=45, y=38)

btn_enviar=Button(frame_jogo, text="TENTAR",command=tentar, bg="green",cursor="hand2",fg=preto,font=("Ivy 10 bold"), relief="sunken",padx=3, pady=2)
btn_enviar.place(x=165, y=65)


lbl_dev=Label(frame_feedback, text="Desenvolvedor: Benson Raúl, bensonraul7@gmail.com", font=("Arial 8"), bg="white")
lbl_dev.place(x=25, y=105)


win.mainloop()