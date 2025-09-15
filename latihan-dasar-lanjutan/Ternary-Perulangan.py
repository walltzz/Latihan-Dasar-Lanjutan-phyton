# Ternary
a = 3
b = "Bilangan Genap" if a % 2 == 0 else "Bilangan Ganjil"
print(b)


# For loop
for i in range(5):
    print(i)

for i in range(5):
    print("Ilmu data itu mudah!")

print("="*50)
for i in range(1, 5, 2):
    print("Ilmu data itu mudah!")

kata = "Saya ingin menguasai ilmu data"
for huruf in kata:
    print(huruf)

for m, n in enumerate(kata):
    print(f"Indeks {m} . {n}")

for i in range(5, 1, -1):
    print("Saya ingin belajar big data")

for i in range(5):
    if i == 2:
        continue
    if i == 4:
        break
    print(i)


 # While loop
hitung = 0
while hitung < 4:
    print("Tetap semangat ya, teman-teman!")
    hitung += 1  