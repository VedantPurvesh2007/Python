# This module helps to calculate more statistical data like calculating mean , median , mode or other aspects of a data set
import statistics

# statistics in python documentations: docs.python.org/3/library/statistics.html where have bunch of functions..

# One of those functions is calculating average of some numbers that you passed-in. for that we have 'mean()' function.

# syntax of mean() : statistics.mean(data) What is data? The syntax tells you it must be a sequence or iterable. This means you don't just have to use a list. You can use a tuple,sets or even a dictionary (though it will average the keys only not values).

# Uncomment to run..
# print(statistics.mean([100,90]))

# list / sets / tuple (same)-
listt = [10, 20, 30, 40]
result = statistics.mean(listt)
# Uncomment to run..
# print(result)

# dictionary (only keys unless it's number)
dict = {100: "math", 90: "science"}
result = statistics.mean(dict)
# Uncomment to run..
print(result)

# NOTE: If we want 'mean' need to apply on values (but it must be only 'numeric' otherwise it will produce 'TypeError') not to keys then explicitly we need to tell like as below..

dict = {"math": 90, "python": 97}
result = statistics.mean(dict.values())
# Uncomment to run..
# print(result)

# NOTE: There are multiple functions on statistics if the time comes to learn will do that in same gemini chat-section to continue learning further : https://gemini.google.com/app/888ab91181f5fac1 <- go there and start directly or read up above things to collect in mind..
