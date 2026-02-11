from math import factorial
from tkinter import *
import math

font=("time new roman",20,"bold")
root=Tk()
root.title("calculator")
equation=StringVar()
def set_number(num):
    equation.set(equation.get() + num)
def btn_click(item):
    text=equation.get()
    if str(item).isdigit():
        text=text.replace(",","")
        text+=str(item)
        parts=text.split()
        last=parts[-1]
        if last.isdigit():
            parts[-1]="{:,}".format(int(last))
            equation.set(' '.join(parts))
    else:
            equation.set(text+str(item))

def backspace():
    value=equation.get()
    if value:
        equation.set(value[:-1])

def cal_eq():
    normal=equation.get()
    normal = normal.replace("%", "/100")
    result=eval(normal,{
        "math":math,
        "log":math.log,
        "ln":math.log,
        "fact":math.factorial,
        "pi":math.pi,
        "sin":lambda x:math.sin(math.radians(x)),
        "cos":lambda x:math.cos(math.radians(x)),
        "tan":lambda x:math.tan(math.radians(x)),
    }
                )
    equation.set("{:,}".format(result))
    equation.set(f"{equation.get():,2f}")
    equation.set(f"{normal}")
def set_sign(sign):
   eq=equation.get()
   operators="**-*/**0.5logsin"
   last_char=eq[-1]
   if last_char in operators:
       equation.set(eq[:-1] + sign)
   else:
       equation.set(eq + sign)






screen=Label(textvariable=equation,font=font,padx=40,pady=30,fg="#222222")
screen.grid(columnspan=4)

point_btn=Button(text=".",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("."))

point_btn.grid(row=1,column=1)


percent_btn=Button(text="%",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("%"))

percent_btn.grid(row=1,column=0)

backspace_btn=Button(text="Back",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=backspace)

backspace_btn.grid(row=2,column=3)


pi_btn=Button(text="pi",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("pi"))

pi_btn.grid(row=2,column=2)


fact_btn=Button(text="fact",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("fact"))

fact_btn.grid(row=2,column=1)


ln_btn=Button(text="ln",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("ln"))

ln_btn.grid(row=2,column=0)


sin_btn=Button(text="sin",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("sin"))

sin_btn.grid(row=3,column=0)
cos_btn=Button(text="cos",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("cos"))

cos_btn.grid(row=3,column=1)
tan_btn=Button(text="tan",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("tan"))

tan_btn.grid(row=3,column=2)
plus_btn=Button(text="+",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("+"))

plus_btn.grid(row=3,column=3)


parantez1_btn=Button(text=")",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number(")"))

parantez1_btn.grid(row=4,column=3)


parantez_btn=Button(text="(",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("("))

parantez_btn.grid(row=4,column=2)


log_btn=Button(text="log",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("log"))

log_btn.grid(row=4,column=1)

jazr_btn=Button(text="**0.5",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("**0.5"))

jazr_btn.grid(row=4,column=0)

btn7=Button(text="7",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("7"))

btn7.grid(row=5,column=0)
btn8=Button(text="8",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("8"))
btn8.grid(row=5,column=1)
btn9=Button(text="9",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("9"))
btn9.grid(row=5,column=2)
pow_btn=Button(text="**",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_sign("**"))
pow_btn.grid(row=5,column=3)
btn4=Button(text="4",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("4"))
btn4.grid(row=6,column=0)
btn5=Button(text="5",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("5"))
btn5.grid(row=6,column=1)
btn6=Button(text="6",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("6"))
btn6.grid(row=6,column=2)
minus_btn=Button(text="-",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_sign("-"))
minus_btn.grid(row=6,column=3)
btn1=Button(text="1",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("1"))
btn1.grid(row=7,column=0)
btn2=Button(text="2",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("2"))
btn2.grid(row=7,column=1)
btn3=Button(text="3",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("3"))
btn3.grid(row=7,column=2)
multiply_btn=Button(text="*",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_sign("*"))
multiply_btn.grid(row=7,column=3)
clear_btn=Button(text="c",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:equation.set(""))
clear_btn.grid(row=8,column=0)
btn0=Button(text="0",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_number("0"))
btn0.grid(row=8,column=1)
equal_btn=Button(text="=",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:cal_eq())
equal_btn.grid(row=8,column=2)
divistion_btn=Button(text="÷",font=font,width=4,height=1,fg="#FB9B8F",bg="#458B73",activebackground="#111F35",activeforeground="#FFA47F",command=lambda:set_sign("/"))
divistion_btn.grid(row=8,column=3)









mainloop()