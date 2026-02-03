import xmltodict
with open("r1.xml") as file:
    file_read = file.read()
    
data = xmltodict.parse(file_read)
print(data)