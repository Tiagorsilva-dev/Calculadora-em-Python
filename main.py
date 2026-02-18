from tkinter import *
from tkinter import ttk

c1='#363636'
c2='#e3e5e6'
c3="#000000"
c4="#333333"
c5="#e78325"
c6="#9e9c9b"


janela = Tk()
janela.title('Calculadora')
janela.geometry('235x310')
janela.config(bg=c3)

frame_tela = Frame(janela,width=235,height=50, bg=c3)
frame_tela.grid(row=0,column=0)
frame_corpo = Frame(janela,width=235,height=268)
frame_corpo.grid(row=1,column=0)

todos_valores = ''

valor_texto=StringVar ()

def evento(evento):
    
    global todos_valores

    todos_valores= todos_valores + str(evento)

    valor_texto.set(todos_valores)

def calcular():
    global todos_valores
    try:
        resultado = eval(todos_valores)         
        todos_valores = str(resultado)           
        valor_texto.set(todos_valores)       
    except:
        valor_texto.set("Erro")
        todos_valores = ""


def limpar():
    global todos_valores
    todos_valores=" "
    valor_texto.set("  ")

applabel=Label(frame_tela, textvariable=valor_texto,width=16,height=2,padx=7, relief=FLAT, anchor='e', justify=RIGHT, font=('Ivy 18 '), bg=c3, fg=c2)
applabel.place(x=0,y=0)

b1=Button(frame_corpo, text='C', width=11, height=2, bg=c6, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE, command=limpar)
b1.place(x=0, y=0)
b2=Button(frame_corpo, text='%', width=5, height=2, bg=c6, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('%'))
b2.place(x=118,y=0)
b3=Button(frame_corpo, text='/', width=5, height=2, bg=c5, fg=c2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE,command=lambda: evento('/'))
b3.place(x=177,y=0)

b4=Button(frame_corpo, text='7', width=5, height=2, bg=c4, fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('7'))
b4.place(x=0,y=52)
b5=Button(frame_corpo, text='8', width=5, height=2, bg=c4, fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('8'))
b5.place(x=59,y=52)
b6=Button(frame_corpo, text='9', width=5, height=2, bg=c4, fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('9'))
b6.place(x=118,y=52)
b7=Button(frame_corpo, text='*', width=5, height=2, bg=c5, fg=c2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE,command=lambda: evento('*'))
b7.place(x=177,y=52)

b8=Button(frame_corpo, text='4', width=5, height=2, bg=c4, fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('4'))
b8.place(x=0,y=104)
b9=Button(frame_corpo, text='5', width=5, height=2, bg=c4, fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('5'))
b9.place(x=59,y=104)
b10=Button(frame_corpo, text='6', width=5, height=2, bg=c4, fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('6'))
b10.place(x=118,y=104)
b11=Button(frame_corpo, text='-', width=5, height=2, bg=c5, fg=c2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE,command=lambda: evento('-'))
b11.place(x=177,y=104)

b12=Button(frame_corpo, text='1', width=5, height=2, bg=c4, fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('1'))
b12.place(x=0,y=156)
b13=Button(frame_corpo, text='2', width=5, height=2, bg=c4, fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('2'))
b13.place(x=59,y=156)
b14=Button(frame_corpo, text='3', width=5, height=2, bg=c4, fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('3'))
b14.place(x=118,y=156)
b15=Button(frame_corpo, text='+', width=5, height=2, bg=c5, fg=c2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE,command=lambda: evento('+'))
b15.place(x=177,y=156)

b1=Button(frame_corpo, text='0', width=11, height=2, bg=c4,fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('0'))
b1.place(x=0, y=208)
b2=Button(frame_corpo, text='.', width=5, height=2, bg=c4,fg=c2, font=('Ivy 13 bold'),relief=RAISED, overrelief=RIDGE,command=lambda: evento('.'))
b2.place(x=118,y=208)
b3=Button(frame_corpo, text='=', width=5, height=2, bg=c5, fg=c2, font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE,command=calcular)
b3.place(x=177,y=208)

janela.mainloop()