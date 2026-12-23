day_number = int(input("ENTER DAY NUMBER WHICH:"))
# WHILE USING (in) <- KEYWORD IN DICTIONARY IT ONLY OPERATES ON KEYS NOT IN VALUES OF KEY.
# NOTE: THE FLOW OF 'in' <- KEYWORD IS FROM LEFT TO RIGHT.

def get_nameOf_day(day_number):
    if day_number in (6, 7):
        return "WEAK-END TIME"
    else:
        days = {
            1: "Monday", 
            2: "Tuesday", 
            3: "Wednesday", 
            4: "Thursday", 
            5: "Friday"
            }
        return days.get(day_number, "INVALID")

print("OUTPUT OF ENTERED NUMBER IS:", get_nameOf_day(day_number))
