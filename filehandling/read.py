f = open("filehandling/test.text")
data = f.read()
line1 = f.readline()

print(data)
print(line1)
f.close()
