print("=== PROGRAM GANJIL ===")

n = int(input("Masukkan bilangan: "))

if n <= 0:
    print("Masukkan harus lebih dari 0")
else:
    if n % 2 == 1:
        print("Bilangan Ganjil")
    else:
        print("Bukan bilangan ganjil")

    print("\nBilangan ganjil dari 1 sampai", n, ":")
    for i in range(1, n+1):
        if i % 2 == 1:
            print(i, end=" ")

    print("\n\nBilangan ganjil pertama sebanyak", n, ":")
    i = 1
    count = 0

    while count < n:
        print(i, end=" ")
        i += 2
        count += 1