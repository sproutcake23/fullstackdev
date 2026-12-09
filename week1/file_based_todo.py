def add_item(task):
    with open("todos.txt","a",encoding="utf-8") as f:
        f.write(task+"\n")

def view_item():
    try:
        with open("todos.txt","r",encoding="utf-8") as f:
            print(f.read())
    except FileNotFoundError:
        print("File todos.txt not found. "
              "Please Create todos.txt before adding any task")

while True:
    print("")
    print("File based todo list\n")
    print("1.Add task\n2.View all tasks\nType 0 to exit")
    inp = int(input())
    if inp == 0:
        print("Exiting...")
        break
    elif inp == 1:
        task = input("Enter your task :")
        add_item(task)
    elif inp == 2:
        view_item()
    else:
        print("please enter the correct option")