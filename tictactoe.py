from tkinter import *
from tkinter import messagebox
import winsound
root = Tk()
root.geometry('400x500')
root.title('Хрестики-нулики')
root.configure(bg='#fac166')
is_crosses_turn = True # перший хід хрестиків
is_game_over = False
#messagebox.showinfo('Діалогове вікно', 'Привіт!')
def play_sound(kind):
    if kind == 'move':
        winsound.Beep(600, 80)
    elif kind == 'win':
        winsound.Beep(500, 150)
        winsound.Beep(700, 150)
        winsound.Beep(900, 300)
    elif kind == 'draw' :
        winsound.Beep(450, 200)
        winsound.Beep(400, 300)
play_sound('win')
play_sound('move')
play_sound('draw')
def on_button_click(event):
    global is_crosses_turn
    button = event.widget
    if button['state'] == 'disabled' or is_game_over:
        return
    if is_crosses_turn:
        button.configure(text='x')
        row_index = button.row_index
        column_index = button.column_index
        points[row_index][column_index] = 1
    else:
        button.configure(text='o')
        row_index = button.row_index
        column_index = button.column_index
        points[row_index][column_index] = -1
    is_crosses_turn = not is_crosses_turn
    button['state'] = 'disabled'
    play_sound('move')
    check_points()
    check_for_draw()

def check_for_draw():
    global is_game_over
    if is_game_over:
        return
    is_draw = True
    for row_index in range(3):
        for column_index in range(3):
            if points[row_index][column_index] == 0:
                is_draw = False
                break
    if is_draw:
        is_game_over = True
        play_sound('draw')
        messagebox.showinfo('Гру скінчено', 'Нічия')

def check_points():
    check_points_for_win(
        points[0][0], points[0][1], points[0][2]) #1р
    check_points_for_win(
        points[1][0], points[1][1], points[1][2]) #2р
    check_points_for_win(
        points[2][0], points[2][1], points[2][2]) #3р

    check_points_for_win(
        points[0][0], points[1][0], points[2][0])
    check_points_for_win(
        points[0][1], points[1][1], points[2][1])
    check_points_for_win(
        points[0][2], points[1][2], points[2][2])

    check_points_for_win(
        points[0][0], points[1][1], points[2][2])
    check_points_for_win(
        points[0][2], points[1][1], points[2][0])

def check_points_for_win(p1, p2, p3):
    global is_game_over
    sum = p1 + p2 + p3
    if sum == 3:
        is_game_over = True
        play_sound('win')
        messagebox.showinfo('Перемога!',
                            'Хрестики перемогли!')
    if sum == -3:
        is_game_over = True
        play_sound('win')
        messagebox.showinfo('Перемога!',
                            'Нулики перемогли!')

points = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
    ]
buttons = []
for row_index in range(3):
    row = []
    for column_index in range(3):
        button = Button(width=10, height=4, bg="blue")
        button.grid(row=row_index, column=column_index, padx=20, pady=20)
        button.bind('<Button-1>', on_button_click)
        button.row_index = row_index
        button.column_index = column_index
        row.append(button)
    buttons.append(row)
    

root.mainloop()
