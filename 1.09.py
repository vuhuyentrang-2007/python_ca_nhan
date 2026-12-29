r1=float(input("Nhap R1:"))
r2=float(input("Nhap R2:"))
u=float(input("Nhap U:"))
r_noi_tiep=r1+r2
i_noi_tiep=u/r_noi_tiep
r_song_song=(r1*r2)/(r1+r2)
i_song_song=u/r_song_song
print("noi tiep: R={:.2f} ohm".format(r_noi_tiep),"I={:.2f} A".format(i_noi_tiep))
print("song song: R={:.2f} ohm".format(r_song_song),"I={:.2f} A".format(i_song_song))