maze = [
    "#########",
    "#P      #",
    "# ##### #",
    "# #   # #",
    "# # # # #",
    "#   #   #",
    "##### E##",
    "#########"
]

player_x = 0
player_y = 0

for y in range(len(maze)):
    for x in range(len(maze[y])):
        if maze[y][x] == "P":
            player_x = x
            player_y = y

exit_x = 0
exit_y = 0

for y in range(len(maze)):
    for x in range(len(maze[y])):
        if maze[y][x] == "E":
            exit_x = x
            exit_y = y


def show_maze():
    print("\n" * 3)
    for row in maze:
        print(row)
    print("\nW-вверх S-вниз A-влево D-вправо Q-выход")


game_running = True

while game_running:
    show_maze()

    command = input("Ваш ход: ").lower()

    if command == "q":
        print("Выход из игры.")
        break

    # Новая позиция
    new_x = player_x
    new_y = player_y

    if command == "w":
        new_y = player_y - 1
    elif command == "s":
        new_y = player_y + 1
    elif command == "a":
        new_x = player_x - 1
    elif command == "d":
        new_x = player_x + 1
    else:
        print("Неправильная команда!")
        input("Нажмите Enter...")
        continue

    if new_y < 0 or new_y >= len(maze):
        print("Граница!")
        input("Нажмите Enter...")
        continue

    if new_x < 0 or new_x >= len(maze[0]):
        print("Граница!")
        input("Нажмите Enter...")
        continue

    if maze[new_y][new_x] == "#":
        print("Стена!")
        input("Нажмите Enter...")
        continue

    if new_x == exit_x and new_y == exit_y:
        maze[player_y] = maze[player_y][:player_x] + " " + maze[player_y][player_x + 1:]
        maze[new_y] = maze[new_y][:new_x] + "P" + maze[new_y][new_x + 1:]
        show_maze()
        print("\n*** ПОБЕДА! Вы нашли выход! ***")
        game_running = False
        continue

    maze[player_y] = maze[player_y][:player_x] + " " + maze[player_y][player_x + 1:]

    player_x = new_x
    player_y = new_y

    maze[player_y] = maze[player_y][:player_x] + "P" + maze[player_y][player_x + 1:]

print("\nИгра окончена.")