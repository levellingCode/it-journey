# Data Manager untuk mencatat dan menampilkan data

# Menyimpan data pengguna
users = []

def add_user(name, age):
    """Menambahkan pengguna ke daftar."""
    users.append({"name": name, "age": age})

def display_users():
    """Menampilkan semua pengguna."""
    if not users:
        print("Tidak ada pengguna.")
    else:
        for user in users:
            print(f"Nama: {user['name']}, Umur: {user['age']}")

# Input dari pengguna
while True:
    name = input("Masukkan nama pengguna (atau ketik 'exit' untuk keluar): ")
    if name.lower() == 'exit':
        break
    age = input("Masukkan umur: ")

    # Memasukkan data pengguna
    add_user(name, int(age))

# Menampilkan semua data
print("\nDaftar Pengguna:")
display_users()

