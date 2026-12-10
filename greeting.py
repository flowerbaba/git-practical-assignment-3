def greet(name):
    return f"Hello, {name}! Welcome to Git practice."


if __name__ == "__main__":
    name = input("Enter your name: ").strip()
    if name == "":
        print("Error: name cannot be empty.")
    else:
        print(greet(name))
