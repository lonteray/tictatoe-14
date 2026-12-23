from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry('400x500')
root.title('Хрестики-нулики')
root.configure(bg='#fac166')
is_crosses_turn = True # перший хід хрестиків
is_game_over = False

def update_turn_label():
    turn_label.configure(text=f"Зараз ходить: {'X' if is_crosses_turn else 'O'}")
#messagebox.showinfo('Діалогове вікно', 'Привіт!')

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

    update_turn_label()
  
    button['state'] = 'disabled'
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
        messagebox.showinfo('Перемога!',
                            'Хрестики перемогли!')
    if sum == -3:
        is_game_over = True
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
turn_label = Label(root, font=('Arial', 14), bg='#fac166')
turn_label.grid(row=3, columnspan=3, pady=10)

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
