def read_todo(filename="todo.txt"):
    with open("filename", "r") as file:
        my_todos = file.readlines()
    return my_todos


def write_todo(todos,filename="todo.txt"):
    with open("filename", "w") as file:
        file.writelines(todos)


if __name__ == "__main__":
    print("this is a test line")
    print(read_todo())