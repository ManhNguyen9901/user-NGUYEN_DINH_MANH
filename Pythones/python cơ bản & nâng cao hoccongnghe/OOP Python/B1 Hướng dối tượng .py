lass SinhVien:  # Thêm dấu :
    def __init__(self, Hoten, QueQuan, Diemthi):  # Thêm dấu :
        self.Hoten = Hoten
        self.QueQuan = QueQuan
        self.Diemthi = Diemthi  

sv1 = SinhVien("Đình Mạnh", "Hà Tay", "10")  # Tạo đối tượng đúng cách

print(sv1.Hoten)  # In thuộc tính