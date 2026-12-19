# File Handling in Python - Count Lines Not Starting with 'T'
count = 0

with open("story.txt", "r") as file:
    for line in file:
        if line and line[0] != 'T':
            count += 1

print("Number of lines not starting with 'T':", count)
