khoi_luong=float(input("Nhap khoi luong (kg): "))
trong_luc_trai_dat=khoi_luong*9.8
print("Trong luc trai dat la:{:.2f}".format(trong_luc_trai_dat))
trong_luc_mat_trang=khoi_luong*1.62
print("Trong luong mat trang la:{:.2f}".format(trong_luc_mat_trang))
ti_so=trong_luc_trai_dat/trong_luc_mat_trang
print("Ti so trong luc trai dat va mat trang la:{:.2f}".format(ti_so))