color=input("enter a color:")
match color:
    case "red":
        print("stop")
    case "green":
        print("go")
    case "yellow":
        print("wait")
    case _:
        print("invalid")  


# multiple values ek case m 

day = 6

match day:
    case 1 | 2 | 3 | 4 | 5:
        print("Weekday")
    case 6 | 7:
        print("Weekend")
    case _:
        print("Invalid day")         

     