
# File processor 
# PART 1 --- Sneek peek

n = int(input("How many characters to preview ? "))

file = open("class_notes.txt", "r")
print(file.read(n))
file.close()
print()


# PART 2 --- All lines as a list 

file = open("class_notes.txt", "r")
lines = file.readlines()
file.close()

print("Total lines :", len(lines))
for t in range(len(lines)):
    print(t + 1, "->", lines[t].strip())
print()


# PART 3 --- Filter lines

word = input("Skip lines starting with: ")

file = open("class_notes.txt", "r")
for line in file:
    if line.startswith(word):
        print("skip ->", line.strip())
    else:
        print("keep ->", line.strip())
file.close()
print()


# PART 4 --- Copy Odd Lines to New File
file = open("class_notes.txt", "r")
lines = file.readlines()
file.close()

out = open("odd-lines.txt", "w")
for i in range(0, len(lines), 2):
    out.write(lines[i])
out.close()

print("Odd lines saved to odd-lines.txt")
