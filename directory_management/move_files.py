import os
import shutil

# 1. создаём папку dir1
if not os.path.exists("dir1"):
    os.mkdir("dir1")

# 2. создаём файл file.txt
with open("file.txt", "w") as f:
    f.write("This is a test file.")

print("File and directory created")

# 3. move
shutil.move("file.txt", "dir1/file.txt")
print("Moved")

# 4. copy
shutil.copy("dir1/file.txt", "copy.txt")
print("Copied")

# 5. move обратно
shutil.move("dir1/file.txt", "file.txt")
print("Moved back")

# 6. list inside
print(os.listdir("dir1"))  # должно быть []

# 7. удалить папку
os.rmdir("dir1")
print("Deleted dir")