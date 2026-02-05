# Data Manager untuk mencatat dan menyimpan data pengguna

# Menyimpan data pengguna dalam list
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

def save_data_to_file():
    """Menyimpan data pengguna ke file."""
    with open("data.txt", "w") as file:
        for user in users:
            file.write(f"{user['name']},{user['age']}\n")
    print("Data telah disimpan ke file data.txt")

def load_data_from_file():
    """Memuat data pengguna dari file."""
    try:
        with open("data.txt", "r") as file:
            for line in file:
                name, age = line.strip().split(",")
                add_user(name, int(age))
    except FileNotFoundError:
        print("File tidak ditemukan. Memulai dengan data kosong.")

# Memuat data sebelumnya
load_data_from_file()

# Input dari pengguna
while True:
    name = input("Masukkan nama pengguna (atau ketik 'exit' untuk keluar): ")
    if name.lower() == 'exit':
        break
    age = input("Masukkan umur: ")

    # Validasi input
    try:
        age = int(age)
        if age <= 0:
            print("Umur harus lebih dari 0.")
            continue
    except ValueError:
        print("Masukkan umur yang valid.")
        continue

    # Memasukkan data pengguna
    add_user(name, age)

# Menyimpan data pengguna ke file
save_data_to_file()

# Menampilkan semua data
print("\nDaftar Pengguna:")
display_users()

