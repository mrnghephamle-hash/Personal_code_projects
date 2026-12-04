# File writing
# import os
# filepath = os.path.join("C:", "Documents", "file.txt")
# with open(filepath, "w") as f:
#   data = ""
#   while data != "x":
#         data = input("enter next country: ")
#       if data != "x":
#            subdata = input("enter the capital: ")
#             line = data + ", " + subdata
#             f.write(line+"\n")

# File reading
import os
filepath = os.path.join("C:", "Documents", "file.txt")
score = 0
with open(filepath, "r") as f:
    for line in f:
        line = line.strip()
        country, capital = line.split(", ")
        print("what is the capital of "+country+"? ", end="")
        answer = input().lower()
        if answer == capital.lower():
            print("correct")
            score += 1
        else:
            print("incorrect, the capital is "+capital)
print("you score is:", score)