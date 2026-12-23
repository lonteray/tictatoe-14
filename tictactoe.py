from tkinter import *
from tkinter import messagebox
import winsound
root = Tk()
root.geometry('400x500')
root.title('Хрестики-нулики')
root.configure(bg='#fac166')
is_crosses_turn = True # перший хід хрестиків
is_game_over = False

def update_turn_label():
    turn_label.configure(text=f"Зараз ходить: {'X' if is_crosses_turn else 'O'}")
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
x_wins = 0
o_wins = 0
draws = 0
score_label = Label(
    root,
    text="X: 0 | O: 0 | Нічиї: 0",
    font=("Arial", 14)
)
score_label.grid(row=5, column=0, columnspan=3)

def update_score_label():
    score_label.config(
        text=f"X: {x_wins} | O: {o_wins} | Нічиї: {draws}"
    )

#window
window_width = 400
window_height = 500
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2
root.geometry(f'{window_width}x{window_height}+{x}+{y}') 

root.resizable(False, False)
def on_closing():
    answer = messagebox.askyesno(
        'Вихід',
        'Ви справді хочете вийти?'
    )
    if answer:
        root.destroy()

root.protocol('WM_DELETE_WINDOW', on_closing)


key_to_coords= {
    '7': (0, 0), '8': (0,1), '9': (0, 2),
    '4': (1, 0), '5': (1,1), '6': (1, 2),
    '1': (2, 0), '2': (2,1), '3': (2, 2),
}

def make_move(row_index, column_index):
    global is_crosses_turn
    button = buttons[row_index][column_index]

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

    update_turn_label()
  
    button['state'] = 'disabled'
    play_sound('move')
    check_points()
    check_for_draw()

def on_button_click(event):
    button = event.widget
    make_move(button.row_index, button.column_index)

def on_key_press(event):
    key = event.keysym
    if key.startswith('KP_'):
        key = key.replace('KP_','')

    if key in key_to_coords:
        row_index, column_index = key_to_coords[key]
        make_move(row_index, column_index)


def check_for_draw():
    global is_game_over, draws
    if is_game_over:
        return
    is_draw = True
    for row_index in range(3):
        for column_index in range(3):
            if points[row_index][column_index] == 0:
                is_draw = False
                break
    if is_draw:
        draws += 1
        is_game_over = True
        play_sound('draw')
        update_score_label()
        messagebox.showinfo('Гру скінчено', 'Нічия')

def check_points():
    check_points_for_win((0, 0), (0, 1), (0, 2)) # 1 рядок
    check_points_for_win((1, 0), (1, 1), (1, 2)) # 2 рядок
    check_points_for_win((2, 0), (2, 1), (2, 2)) # 3 рядок

    check_points_for_win((0, 0), (1, 0), (2, 0))
    check_points_for_win((0, 1), (1, 1), (2, 1))
    check_points_for_win((0, 2), (1, 2), (2, 2))

    check_points_for_win((0, 0), (1, 1), (2, 2))
    check_points_for_win((0, 2), (1, 1), (2, 0))

def check_points_for_win(pos1, pos2, pos3):
    global is_game_over, x_wins, o_wins

    if is_game_over:
        return

    p1 = points[pos1[0]][pos1[1]]
    p2 = points[pos2[0]][pos2[1]]
    p3 = points[pos3[0]][pos3[1]]

    sum = p1 + p2 + p3

    if sum == 3 or sum == -3:
        is_game_over = True
        play_sound('win')
        buttons[pos1[0]][pos1[1]].configure(
            bg='#CCFFCC')
        buttons[pos2[0]][pos2[1]].configure(
            bg='#CCFFCC')
        buttons[pos3[0]][pos3[1]].configure(
            bg='#CCFFCC')

        if sum == 3:
            x_wins += 1
            messagebox.showinfo('Перемога!', 'Хрестики перемогли!')
        else:
            o_wins += 1
            messagebox.showinfo('Перемога!', 'Нулики перемогли!')
        update_score_label()

points = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

buttons = []
for row_index in range(3):
    row = []
    for column_index in range(3):
        button = Button(width=10, height=4)
        button.grid(row=row_index, column=column_index, padx=20, pady=20)
        button.bind('<Button-1>', on_button_click)
        button.row_index = row_index
        button.column_index = column_index
        row.append(button)
    buttons.append(row)

def reset_game():
    global points, is_crosses_turn, is_game_over

    is_crosses_turn = True
    is_game_over = False

    points = [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ]

    for row in buttons:
        for button in row:
            button['text'] = ''
            button['state'] = NORMAL
            button.configure(bg='white')

    
root.bind('<Key>', on_key_press)
turn_label = Label(root, font=('Arial', 14), bg='#fac166')
turn_label.grid(row=3, columnspan=3, pady=10)

button_new_game = Button(root, text='Нова гра', command=reset_game,
                         width=14,
                         height=1,
                         font=('Arial', 14))
button_new_game.grid(row=4, column=1, pady=10)

update_turn_label()

def show_rules():
    try:
        with open('instruction', 'r', encoding='utf-8') as file:
            rules_text = file.read()
        messagebox.showinfo('Правила', rules_text)
    except FileNotFoundError:
        messagebox.showerror('Помилка', 'Файл instruction.txt не знайдено!')

def show_about():
    messagebox.showinfo('Про програму', 'Хрестики-нулики\nАвтори: Деменко Ярослав та 11-А клас')

def exit_game():
    if messagebox.askyesno('Вихід', 'Ви дійсно хочете вийти з гри?'):
        root.quit()

main_menu = Menu(root)
game_menu = Menu(main_menu, tearoff=0)
game_menu.add_command(label='Правила', command=show_rules)
game_menu.add_command(label='Про програму', command=show_about)
game_menu.add_separator()
game_menu.add_command(label='Вихід', command=exit_game) # змінено з root.quit на exit_game
main_menu.add_cascade(label='Гра', menu=game_menu)
root.config(menu=main_menu)

root.mainloop()
