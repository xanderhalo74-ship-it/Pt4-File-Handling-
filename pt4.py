file=open("cod.txt", "r")
print("File in read mode")
print(file.read())
file.close()
filewr = open("cod.txt", "w")
filewr.write("This is a class at Codingal.")
filewr.close()
fileap = open("cod.txt", "a")
fileap.write("/n We are learning coding at CD(Codingal).")
fileap.close()



