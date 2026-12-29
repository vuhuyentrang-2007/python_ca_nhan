so_nguyen_tu_c=int(input("Nhap so nguyen tu C:"))
so_nguyen_tu_h=int(input("Nhap so nguyen tu H:"))
so_nguyen_tu_o=int(input("Nhap so nguyen tu O:"))
if (so_nguyen_tu_c<0) or (so_nguyen_tu_h<0) or(so_nguyen_tu_o<0):
    print("so nguyen tu khong hop le")
else:
    khoi_luong_mol=so_nguyen_tu_c*12+so_nguyen_tu_h*1+so_nguyen_tu_o*16
    print("khoi luong mol la:",khoi_luong_mol)