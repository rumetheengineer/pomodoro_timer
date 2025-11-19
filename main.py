from tkinter import *


COLOUR="#eddbbc"
BRICK="#BB3E00"
ORANGE="#F7AD45"
GREEN= "#d1421a"
timer=None
current_count =0
reps=1
is_running=False
been_reset=False
STUDY_TIME=25*60
SHORT_BREAK=5*60
LONG_BREAK=15*60

window = Tk()
window.title("Pomodoro Timer")
window.minsize(600, 600)
window.config(bg=COLOUR, padx=5, pady=10)

tomato_study= PhotoImage(file="study_start.png")
tomato_break= PhotoImage(file="study_break.png")
tomato_pause= PhotoImage(file="study1.png")

def update_timer(count):
    global timer
    minutes = int(count / 60)
    seconds = count % 60
    canvas.itemconfig(ticker, text=f"{minutes:02}:{seconds:02}")

def countdown():
    global timer, reps, current_count, is_running
    if not is_running:
        return

    if current_count > 0 and is_running:
        update_timer(current_count)
        current_count-=1
        timer=window.after(1000, countdown)
    elif current_count==0 and is_running:
        reps+=1
        is_running=False
        start()

def set_timer(count):
    global current_count
    current_count=count
    update_timer(current_count)

def start():
    global is_running, been_reset
    global reps
    start_button.config(state="disabled")
    pause_button.config(state="normal")
    reset_button.config(text="RESET")
    been_reset=False
    is_running=True
    if reps % 8 == 0:
        #longbreak
        canvas.itemconfig(tomato, image=tomato_break)
        timer_text.config(text="LONG BREAK")
        set_timer(LONG_BREAK)
        countdown()

    elif reps % 2 ==0:
        canvas.itemconfig(tomato, image=tomato_break)
        timer_text.config(text="SHORT BREAK")
        set_timer(SHORT_BREAK)
        countdown()

    else:
        canvas.itemconfig(tomato, image=tomato_study)
        timer_text.config(text="STUDY ")
        set_timer(STUDY_TIME)
        countdown()

def pause():
    global  is_running,timer
    if not is_running:
        is_running=True
        if reps % 2==0:
            canvas.itemconfig(tomato, image=tomato_break)
            timer_text.config(text="BREAK ")
        else:
            canvas.itemconfig(tomato, image=tomato_study)
            timer_text.config(text="STUDY ")

        pause_button.config(text="PAUSE")
        # start_button.config(state="normal")
        set_timer(current_count)
        countdown()
    else:
        is_running=False
        canvas.itemconfig(tomato, image=tomato_pause)
        timer_text.config(text="PAUSED ")
        pause_button.config(text="RESUME")
        if timer is not None:
            window.after_cancel(timer)
            # timer=None

def reset():
    # if not is_running:
    #     return
    global timer, been_reset,reps

    canvas.itemconfig(ticker, text="00:00")
    start_button.config(state="normal")
    pause_button.config(state="disabled")
    # canvas.itemconfig(tomato, image=tomato_pause)
    if timer is not None:
        window.after_cancel(timer)
        if reps % 8 == 0:
            set_timer(LONG_BREAK)
        elif reps % 2 == 0:
            set_timer(SHORT_BREAK)
        else:
            set_timer(STUDY_TIME)
        timer=None
        reset_button.config(text="RESTART")
    else:
        reps=1
        reset_button.config(text="RESET")
        timer_text.config(text="TIMER")
        canvas.itemconfig(tomato, image=tomato_pause)
        timer=None

def forward():
        global is_running, reps
        reps+=1
        is_running=False
        start_button.config(state="normal")
        reset_button.config(text="RESET")
        if reps % 8==0:
            canvas.itemconfig(tomato, image=tomato_break)
            timer_text.config(text="LONG BREAK")
            set_timer(LONG_BREAK)
        elif reps % 2 ==0:
            canvas.itemconfig(tomato, image=tomato_break)
            timer_text.config(text="SHORT BREAK")
            set_timer(SHORT_BREAK)
        else:
            canvas.itemconfig(tomato, image=tomato_study)
            timer_text.config(text="STUDY")
            set_timer(STUDY_TIME)


def backward():
    global reps
    if reps==1:
        return
    reps -= 1
    is_running=False
    start_button.config(state="normal")
    reset_button.config(text="RESET")
    pause_button.config(text="PAUSE")
    if reps % 8 == 0:
        canvas.itemconfig(tomato, image=tomato_break)
        timer_text.config(text="LONG BREAK")
        set_timer(LONG_BREAK)
    elif reps % 2 == 0:
        canvas.itemconfig(tomato, image=tomato_break)
        timer_text.config(text="SHORT BREAK")
        set_timer(SHORT_BREAK)
    else:
        canvas.itemconfig(tomato, image=tomato_study)
        timer_text.config(text="STUDY")
        set_timer(STUDY_TIME)

backward_skip=Button()
backward_skip.config(command=backward, bg=COLOUR, text="<", font=("Courier", 30, "bold"), fg=BRICK)
backward_skip.grid(row=2, column=0, sticky="w")

forward_skip=Button()
forward_skip.config(command=forward, bg=COLOUR, text=">", font=("Courier", 30, "bold"), fg=BRICK)
forward_skip.grid(row=2, column=4, sticky="w")

timer_text = Label()
timer_text.config(text="TIMER  ", font=("verdana", 35, "bold"), fg=BRICK, bg= COLOUR)
timer_text.grid(row=1, column=1, columnspan=3)

canvas=Canvas(height=600, width=600, highlightthickness=0)
tomato=canvas.create_image(310, 260, image= tomato_pause)

ticker=canvas.create_text(300, 560, font=("helvetica", 30, "bold"), fill=GREEN)
canvas.itemconfig(ticker, text="00:00")
canvas.grid(row=2, column=1, columnspan=3, sticky="ew")

start_button=Button()
start_button.config(width=10, text="START▶️", font=("verdana", 20, "bold"), command=start, bg=ORANGE, fg=BRICK, anchor="e" )
start_button.grid(row=3, column=1)

pause_button=Button()
pause_button.config(width=10, text="PAUSE", font=("verdana", 20, "bold"), command=pause, state="disabled", bg=ORANGE, fg=GREEN)
pause_button.grid(row=3, column=2)

reset_button= Button()
reset_button.config(width=10, text="RESET", font=("verdana", 20, "bold"), command=reset, bg=ORANGE, fg=BRICK)
reset_button.grid(row=3, column=3)



window.mainloop()
