fd = open("data/sample.txt", "rt")
print("read the file sample.txt fd", fd.read())
with open("data/sample.txt", "a") as f :
    f.write("@@@shivam")

with open("data/sample.txt") as fd :
    print("read after write : ", fd.read())
