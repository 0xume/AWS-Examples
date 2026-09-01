import hashlib

with open("myfile.txt") as file:
    data = file.read()
    hash = hashlib.sha1(data.encode('utf-8')).hexdigest()
    print(hash)