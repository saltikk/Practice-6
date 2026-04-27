import shutil, os

# 0. создаём исходный файл
with open("file.txt", "w") as f:
    f.write("Hello, this is a test file.")

print("file.txt created")

# 1. copy
shutil.copy("file.txt", "copy.txt")
print("Copied")

# 2. copy2 (копирует вместе с метаданными)
shutil.copy2("file.txt", "copy2.txt")
print("Copied with metadata")

# 3. move
shutil.move("copy.txt", "moved.txt")
print("Moved")

# 4. delete
os.remove("moved.txt")
print("Deleted")

# 5. обработка ошибки
try:
    os.remove("no.txt")
except FileNotFoundError:
    print("File not found")