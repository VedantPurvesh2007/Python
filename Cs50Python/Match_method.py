name = input("What's your name?").lower()

match name:
    case "rohit" | "hardik":
        print("Mumbai Indians")
    case "virat":
        print("RCB")
    case _:
        print("Who?")