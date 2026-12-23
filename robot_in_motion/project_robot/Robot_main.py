import time


def read_map(file_name):
 grid = []
 with open(file_name, "r", encoding="utf-8") as maps:
     for line in maps:
         element = line.strip().split()
         grid.append(element)
 return grid

def show_map(grid):
    print("original map")
    for line in grid:
        print(line)
    menu()

def show_encoded_map(grid):
    print("encoded map")
    for line in grid:
        encoded_line = []
        for l in line:
           if l == ".":
               encoded_line.append("~")
           else:
               encoded_line.append("x")

        print(encoded_line)
    menu()

def count_obstacles(grid):
    print("Count obstacles")
    total = 0
    for i in range(10):
        for j in range(10):
            if grid[i][j] == "#":
                print(f"row: {i+1}, column: {j+1}")
                total += 1
    print(f"total obstacles: {total}")
    menu()

def move_robot(grid):
    print("Robot Game")
    i = 0
    j = 0
    while i != 10 and j != 10:
        grid[i][j] = "R"
        for line in grid:
            print(line)
        print()
        print("W - move up")
        print("S - move down")
        print("A - move left")
        print("D - move right")
        key = input("Enter a movement command: ")

        if key == "w" and i > 0:
            i -= 1
            if grid[i][j] == "#":
                print("You hit an obstacle, try again")
                reset_map()
        elif key == "s" and i < 9:
            i += 1
            if grid[i][j] == "#":
                print("You hit an obstacle, try again")
                reset_map()
        elif key == "a" and j > 0:
            j -= 1
            if grid[i][j] == "#":
                print("You hit an obstacle, try again")
                reset_map()
        elif key == "d" and j < 9:
            j += 1
            if grid[i][j] == "#":
                print("You hit an obstacle, try again")
                reset_map()
        if grid[9][9] == "R":
            print("congratulations, you reached the destination")
            return menu()
        current_position = grid[i][j]

def move_robot_automatically(grid):
    i = 0
    j = 0
    step = 0

    while i != 10 and j != 10:
        grid[i][j] = "R"
        for line in grid:
            print(line)
        print()

        if step in [0, 1, 5, 6, 8, 9, 16, 17, 18]:
            i += 1
        elif step in [3, 4, 7, 10, 11, 12, 13, 14, 15]:
            j += 1
        elif step == 19:
            grid[j][i] = "R"
            for line in grid:
                print(line)
            print("Solution for the course shown")
            break

        time.sleep(3)
        step += 1
        grid[i][j] = " "



def reset_map():
    m = read_map("map.txt")
    move_robot(m)



def menu():
    print("Choose an option")
    print("1 - Show map")
    print("2 - Show encoded map")
    print("3 - Show number of obstacles")
    print("4 - Robot game")
    print("5 - Robot game (automatic)")
    print("6 - Exit")
    m = read_map("map.txt")
    choice = int(input("choose an option: "))
    if choice == 1:
        show_map(m)
    elif choice == 2:
        show_encoded_map(m)
    elif choice == 3:
        count_obstacles(m)
    elif choice == 4:
        move_robot(m)
    elif choice == 5:
        move_robot_automatically(m)
    elif choice == 6:
        print("program closed")
        return 0
    else:
        print("option does not exist, please enter a valid number")



menu()
