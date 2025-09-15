# If-Else dengan try-except
try:
    ipk_kamu = float(input("Masukkan IPK kamu: "))
    if 4.0 >= ipk_kamu >= 0.0:
        if ipk_kamu >= 3.80:
            print(f"Wah kamu lulus dengan predikat magna cumlaude dengan IPK {ipk_kamu}")
        elif 3.50 <= ipk_kamu < 3.80:
            print(f"Keren! Kamu lulus dengan predikat cumlaude dengan IPK {ipk_kamu}")
        elif 3.00 <= ipk_kamu < 3.50:
            print("IPK kamu cukup stabil")
        elif ipk_kamu < 3.0:
            print("Kamu perlu meningkatkan IPK")
    else:
        print(f"Maaf, IPK {ipk_kamu} di luar rentang yang valid")
except:
    print("Masukkan IPK yang valid ya")
   
   
# match-case
try:
    kode_status = int(input("Masukkan kode status kamu: "))
    print("Kode tersebut berarti:")
    match kode_status:
        case 200:
            print("Berhasil!")
        case 400:
            print("Permintaan Tidak Valid")
        case 401:
            print("Tidak Diizinkan")
        case 402:
            print("Pembayaran Diperlukan")
        case 403:
            print("Dilarang")
        case 404:
            print("Tidak Ditemukan")
        case 500:
            print("Kesalahan Server Internal")
except:
    print("Masukkan kode status yang valid ya")