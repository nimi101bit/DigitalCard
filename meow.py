from PIL import Image,ImageTk
import tkinter as tk
import random
window=tk.Tk()
window.title("Yipeee")
window.configure(bg="#a6baae")
canvas=tk.Canvas(window,width=400,height=400,bg="#a6baae")
scrollbar=tk.Scrollbar(window,orient="vertical",command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)
canvas.pack(side="left",fill="both",expand=True)
scrollbar.pack(side="right",fill="y")
inner_frame=tk.Frame(canvas,bg="#a6baae")
window_id=canvas.create_window((0,0),window=inner_frame,anchor="nw")
def on_frame_configure(event):
  canvas.configure(scrollregion=canvas.bbox("all"))


# 4. Keep inner_frame width matched to canvas width
def on_canvas_configure(event):
  canvas.itemconfig(window_id, width=event.width)


inner_frame.bind("<Configure>", on_frame_configure)
canvas.bind("<Configure>", on_canvas_configure)

label1=tk.Label(inner_frame,text="✧˚₊· GREETINGS ·₊˚✧",font=("",30,"bold"),bg="#a6baae",fg="#5d3e3f")
label1.pack(pady=10)

label2=tk.Label(inner_frame,text="To my dearest, bestestestestest friend",font=("",18,"italic"),bg="#a6baae",fg="#5d3e3f")
label2.pack(pady=10)

img=Image.open("vedhika.jpeg")
img=img.resize((300,400))
img_tk=ImageTk.PhotoImage(img)
label3=tk.Label(inner_frame,image=img_tk)
label3.pack(pady=10)

label4=tk.Label(inner_frame,text="In all her glory!",font=("",15,"italic"),bg="#a6baae",fg="#5d3e3f")
label4.pack(pady=(0,20))

msg=("Hi Vedhika! Look at you! On the big(or small) screen!"
" How's the fame? I hope it doesn't corrupt your nature, please don't fund the AI centres"
" with your millionaire money! I trust that you'll be an ethical celebrity!"
" Be sure to fly to Chennai every now and then to pay yer old pal a visit, on your super duper elite boscy certified "
"private jet.")

msg2=("Life's gotten pretty crowded for the both of us, crowded with college, hostel life "
      "and so many exciting(eh.. kind of) new experiences! Just know that in many social situations "
      "I find myself reminiscing about our times together and wondering how GOATED we'd be, had we enrolled"
      " in the same college! ARGH! Welp, there's no need to despair, we'd become too powerful for reality to contain."
      " Hence, we must exist States apart.")

msg3=("with great power, comes great responsibility... and boscy")

label5=tk.Label(inner_frame,text=msg,font=("",18),wraplength=800,bg="#a6baae",fg="#5d3e3f")
label5.pack(pady=10,padx=10)

label6=tk.Label(inner_frame,text=msg2,font=("",18),wraplength=800,bg="#a6baae",fg="#5d3e3f")
label6.pack(pady=10,padx=10)

label7=tk.Label(inner_frame,text=msg3,font=("",15,"italic"),wraplength=600,bg="#a6baae",fg="#5d3e3f")
label7.pack(pady=10,padx=10)

label8=tk.Label(inner_frame,text="Click the button for a surprise!",font=("",14,"italic"),bg="#a6baae",fg="#5d3e3f")
label8.pack(pady=(50,50))

def imgshow():
  op=["boss1.jpeg","boss2.jpeg","boss3.jpeg","boss4.jpeg","boss5.jpeg","boss6.jpeg",
      "boss7.jpeg","boss8.jpeg","kazzle.jpg","kaz2.jpg","kaz3.jpg","poof.jpg"]
  img2=Image.open(random.choice(op))
  img2=img2.resize((400,400))
  img2_tk=ImageTk.PhotoImage(img2)
  label8.config(image=img2_tk,bg="#ece0ca")
  label8.image=img2_tk
  
  
btn=tk.Button(inner_frame,text="meow",command=imgshow,bg="#a6baae",fg="#5d3e3f",font=("",15,"bold"))
btn.pack(pady=20)

window.mainloop()