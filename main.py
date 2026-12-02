#TYPING SPEED TEST
import tkinter as tk
import random
import time

current_sentence = ''
start_time = 0
time_left = 0
wpm = 0
accuracy = 0.0
test_started = False
sentences = [
    'Building this project was fun!Learning new things!',
    'Programming improves thinking!Python is a easy language to learn',
    'Practice makes man perfect! Be happy! Learn from mistakes!'
]
screen = tk.Tk()
screen.title('Typing Speed Test')


def load_sentence():
    global current_sentence
    current_sentence = random.choice(sentences)
    sentence_label.config(text=current_sentence)

def start_test():
    global time_left
    global test_started
    global username
    username = name_entry.get().strip()
    if username == '':
        sentence_label.config(text='Please enter a name first!')
        return
    title_label.config(text=f"Welcome {username}, here is your typing test - type these sentences provided below !")
    time_left=60
    test_started=False
    timer_label.config(text='Time Left:60s')
    typing_box.delete('1.0',tk.END)
    load_sentence()

def on_key_press(event):
    global test_started
    global start_time
    if not test_started:
        test_started=True
        start_time = time.time()
        start_timer()

def start_timer():
    global time_left
    if time_left>0:
        time_left -= 1
        timer_label.config(text=f'Time Left: {time_left}')
        screen.after(1000,start_timer)
    else:
        calculate_wpm()
        calculate_accuracy()
        typing_box.config(state='disabled')
def calculate_wpm():
    typed_text = typing_box.get('1.0',tk.END).strip()
    elapsed = time.time() - start_time
    words = len(typed_text.split())
    minutes = elapsed/60
    if minutes > 0:
        wpm = int(words/minutes)
    else:
        wpm=0
    sentence_label.config(text=f"{username}'s,Test Completed!")
    wpm_label.config(text=f'WPM: {wpm}')

def calculate_accuracy():
    typed_text = typing_box.get('1.0',tk.END).strip()
    correct = 0
    for i in range(
        min(len(typed_text),len(current_sentence))
    ):
        if typed_text[i] == current_sentence[i]:
            correct += 1
    if len(current_sentence) > 0:
        accuracy = (correct/len(current_sentence))*100
    else:
        accuracy = 0
    accuracy_label.config(text=f'Accuracy:{accuracy:.1f}%')

def restart_test():
    global time_left
    global test_started
    time_left = 60
    test_started = False
    typing_box.config(state='normal')
    typing_box.delete('1.0',tk.END)
    timer_label.config(text = 'Time Left : 60s')
    wpm_label.config(text='WPM:0')
    accuracy_label.config(text='Accuracy:0%')
    load_sentence()
title_label = tk.Label(screen,text='Typing Speed Test',font=('Arial',20,'bold'),fg='blue')
title_label.pack(pady=10)
sentence_label = tk.Label(screen,text='Click Start',wraplength=600,font=('Arial',20,'bold'),fg='red')
sentence_label.pack(pady=20)
name_label = tk.Label(screen,text='Enter your name:',font=('Arial',15,'bold'),fg='black')
name_label.pack(pady=5)
name_entry = tk.Entry(screen,width=25,font=('Arial',15,'bold'))
name_entry.pack(pady=5)

timer_label = tk.Label(screen,text='Time Left: 60s',font=('Arial',12),fg='orange')
timer_label.pack(pady=5)
typing_box = tk.Text(screen,width=60,height=8,font=('Arial',12))
typing_box.pack(pady=15)
typing_box.bind('<Key>',on_key_press)
wpm_label = tk.Label(screen,text='WPM:0',font=('Arial',12),fg='brown')
wpm_label.pack(pady=5)
accuracy_label = tk.Label(screen,text='Accuracy: 0%',font=('Arial',12),fg='orange')
accuracy_label.pack()
startt_button= tk.Button(screen,text='Click Start',command=start_test,fg='violet')
startt_button.pack(pady=15)
reset_button = tk.Button(screen,text='Reset',command = restart_test,fg='green')
reset_button.pack(pady=10)
screen.mainloop()
