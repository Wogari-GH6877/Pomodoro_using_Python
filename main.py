from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
resp=0
timer=None
# ---------------------------- TIMER RESET ------------------------------- # 

# ---------------------------- TIMER MECHANISM ------------------------------- # 

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #


# ---------------------------- UI SETUP ------------------------------- #


window=Tk()
window.title("Pomodoro")
window.minsize(width=500,height=400)
window.config(padx=100,pady=50,bg=YELLOW)

#create canvas
canvas=Canvas(width=200,height=225,bg=YELLOW,highlightthickness=0)
tom_image=PhotoImage(file="tomato.png")

canvas.create_image(100,112,image=tom_image)

def reset():
    window.after_cancel(timer)
    canvas.itemconfig(show_item,text="00:00")
    text_label.config(text="Timer")
    check_mark.config(text="")
    global resp
    resp=0

def start_timer():
    global resp
    resp+=1

    work_time=WORK_MIN*60
    break_time=SHORT_BREAK_MIN*60
    long_break=LONG_BREAK_MIN*60

    if resp%8==0:
        countdown(long_break)
        text_label.config(text="Break",fg=RED)
    elif resp%2==0:
        countdown(break_time)
        text_label.config(text="Break",fg=PINK)

    else:
        countdown(work_time)
        text_label.config(text="Work",fg=GREEN)


def countdown(count):
    count_min=math.floor(count/60)
    count_sec=count%60
    if count_sec<10:
        count_sec=f"0{count_sec}"
    canvas.itemconfig(show_item, text=f"{count_min}:{count_sec}")

    if count>0:
        global timer
        timer=window.after(1000, countdown, count - 1)
    else:
        start_timer()
        marks=""

        for _ in range(math.floor(resp/2)):
            marks+="✔️"
            check_mark.config(text=marks)



show_item=canvas.create_text(102,130,text="00:00",fill="white",font=(FONT_NAME,35,"bold"))

canvas.grid(column=1,row=1)

text_label=Label(text="Timer",fg=GREEN,font=(FONT_NAME,35,"bold"),bg=YELLOW)
text_label.grid(column=1,row=0)

#Start Button
start_button=Button(text="Start",highlightthickness=0,command=start_timer)
start_button.grid(column=0,row=3)
start_button.config(padx=10,pady=3)

#Reset Button
reset_button=Button(text="Reset",highlightthickness=0,command=reset)
reset_button.grid(column=3,row=3)
reset_button.config(padx=10,pady=3)

check_mark=Label(text="",fg=GREEN)
check_mark.grid(column=1,row=3)





window.mainloop()
