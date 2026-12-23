# THE CODE COMBINES DICTIONARY MAPPING (FOR WEEKEND HANDLING) AND LIST-BASED CHECKING (FOR WEEKDAYS) IN ONE FUNCTION.
def TimeOfDay(day):

    # WEEKEND HANDLING
    if day in ("SATURDAY", "SUNDAY"):
        WEEKEND = {"SATURDAY": "10 am", "SUNDAY": "10 am"}
        return f"{day}: {WEEKEND[day]}"  # RETURN THE CORRESPONDING DEFAULT VALUE.

    # WE NOT USE ELSE STATEMENT BECAUSE IF NEED TO ENSURE THE DAY IS VALID AND IT IS MATCHING THE KEY-VALUE VALUE
    # WEEKDAY HANDLING
    WEEKDAYS = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY"]
    VALUE = "6 am"
    DefaultTime = dict.fromkeys(WEEKDAYS, VALUE) # -> THIS CONVERT (LIST -> DICTIONARY) AND BECAUSE OF THAT WE CAN USE 'get()' BELOW TO FETCH DAY 
    if day.upper() in DefaultTime:
        return f"{day}: {DefaultTime.get(day)}"  # NOTE RETURN THE CORRESPONDING DEFAULT VALUE WITH GET METHOD OR ABOVE WEEKEND 'if'
    # STATEMENT METHOD -> LIKE THIS WEEKEND[day] 

    # NOTE : ABOVE if -> STATEMENT{ ->THE `in` -> KEYWORD CHECKS ONLY THE KEYS IN A DICTIONARY, NOT THE VALUES.
    # DefaultTime = {"MONDAY": "6 am", "TUESDAY": "6 am"}

    # print("MONDAY" in DefaultTime)  # True (exists as a key)
    # print("6 am" in DefaultTime)    # False (does not check values)

    # }

    # Invalid day
    return "Invalid day"


# INPUT FROM THE USER
day = input("ENTER THE DAY: ")
print(TimeOfDay(day.upper()))
 