print("=== APLIKASI BANGUN DATAR ===")
nama=input("Masukkan Nama Anda:")
print("Hallo", nama)
print("Selamat datang di aplikasi kami...")


daftarBangunDatar=["1.Persegi","2.Persegi Panjang","3.Segitiga","4.Lingkaran","5.Jajar Genjang","6.Trapesium","7.Layang-Layang","8.Belah Ketupat"]

while True:
    for daftar in daftarBangunDatar:
        print(daftar)
    
        
    pilih=int(input("Pilih Bangun Datar 1-8:"))
    if pilih < 1 or pilih > 8:
        print("Pilihan tidak valid")
        
        continue
    
    if(pilih==1):
        sisi=int(input("Masukkan sisi persegi:"))
        luas=sisi*sisi
        print("Luas persegi adalah", luas)
        keliling=4*sisi
        print("Keliling persegi adalah", keliling)
    elif(pilih==2):
        p=int(input("Masukkan panjang persegi panjang:"))
        l=int(input("Masukkan lebar persegi panjang:"))
        luas=p*l
        print("Luas persegi panjang adalah", luas)
        keliling=2*(p+l)
        print("Keliling persegi panjang adalah", keliling)
    elif(pilih==3):
        a=int(input("Masukkan alas segitiga :"))
        t=int(input("Masukkan tinggi segitiga :"))
        S_a=int(input("Masukkan sisi a segitiga:"))
        S_b=int(input("Masukkan sisi b segitiga:"))
        S_c=int(input("Masukkan sisi c segitiga:"))
        luas=0.5*(a*t)
        print("Luas segitiga adalah", luas)
        keliling=S_a + S_b + S_c
        print("Keliling segitiga adalah" , keliling)
    elif(pilih==4):
        print("Pilih nilai phi:")
        print("1. 3.14")
        print("2. 22/7")

        pilih_phi=int(input("Masukkan pilihan phi (1/2):"))
        if pilih_phi==1:
            phi=3.14
        elif pilih_phi==2:
            phi=22/7
        else:
            print("Pilihan phi tidak valid")
            continue
        d=int(input("Masukkan diameter lingkaran:"))
        r=int(input("Masukkan jari-jari Lingkaran:"))
        luas=phi*r**2
        print("Luas lingkaran adalah", luas)
        keliling=2*phi*r
        print("keliling lingkaran adalah", keliling)
        
    elif(pilih==5):
        a=int(input("Masukkan alas Jajar Genjang:"))
        t=int(input("Masukkasn tinggi jajar genjang:"))
        b=int(input("Masukkan sisi miring jajar genjang:"))
        luas=a*t
        print("Luas jajar genjang adalah", luas)
        keliling=2*(a+b)
        print("Keliling jajar genjang adalah", keliling)
    elif(pilih==6):
        a=int(input("Masukkan sisi sejajar trapesium:"))
        b=int(input("Masukkan sisi sejajar trapesium:"))
        c=int(input("Masukkan sisi miring trapesium:"))
        d=int(input("Masukkan sisi miring trapesium:"))
        t=int(input("Masukkasn tinggi trapesium:"))
        luas=0.5*(a+b)*t 
        print("Luas trapesium adalah", luas)
        keliling=a+b+c+d
        print("Keliling trapesium adalah", keliling)
    elif(pilih==7):
        d1=int(input("Masukkan diagonal 1 layang-layang:"))
        d2=int(input("Masukkan diagonal 2 layang-layang:"))
        S_a=int(input("Masukkan sisi a layang-layang:"))
        S_b=int(input("Masukkan sisi b layang-layang:"))
        luas=0.5*(d1*d2)
        print("Luas layang-layang adalah", luas)
        keliling=2*(S_a+S_b)
        print("Keliling layang-layang adalah", keliling)
    elif(pilih==8):
        d1=int(input("Masukkan diagonal 1 belah ketupat:"))
        d2=int(input("Masukkan diagonal 2 belah ketupat:"))
        s=int(input("Masukkan sisi belah ketupat:"))
        luas=0.5*(d1*d2)
        print("Luas belah ketupat adalah", luas)
        keliling=4*s
        print("Keliling belah ketupat adalah", keliling)
        
        
    hitung=input("ingin hitung lagi (y/n) ?")
    
    if(hitung== 'y'):
        continue
    else:
        break
        
print("TERIMAKASIH TELAH MENGGUNAKAN APLIKASI KAMI. SEMOGA HARIMU MENYENANGKAN", nama)
print("=======Program Selesai=======")