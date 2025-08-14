phonebook= open("phonebook.txt", "r") 
# r = read chi duoc phep doc
# w = write chi duoc phep ghi
# a = append chi duoc phep ghi vao cuoi file
# x = create chi duoc phep tao moi, neu da ton tai se bao loi
# r+ = read va write chi duoc phep doc va ghi       
print(phonebook.readable)

phonebook.close() # dong file
# neu khong dong file se bi loi khi doc va ghi tiep