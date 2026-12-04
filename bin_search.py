import time

def linear_search(my_list, target):
    guesses = 0
    for i in range(len(my_list)):
        guesses += 1
        if my_list[i] == target:
            return (i, guesses)
    return -1

def binary_search(sorted_list, target):
    low = 0
    high = len(sorted_list)
    guesses = 0
    while high >= low:
        mid = (low + high) // 2
        guesses += 1
        if sorted_list[mid] == target:
            return (mid, guesses)
        elif sorted_list[mid] < target:
            low = mid + 1
        elif sorted_list[mid] > target:
            high = mid - 1
    return mid

big_list = list(range(100))
big_list.pop(97)
print(linear_search(big_list, 97))
print(binary_search(big_list, 97))