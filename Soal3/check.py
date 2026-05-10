file_name = input("Masukkan nama file : ")

try:
    handle = open(file_name)
    
    counts = dict()
    
    for line in handle:
        if line.startswith('From '):
            words = line.split()
            email = words[1]
            
            counts[email] = counts.get(email, 0) + 1
            
    print("\n", counts)

except FileNotFoundError:
    print(f"File '{file_name}' tidak ditemukan. Pastikan file ada di folder yang sama.")
except Exception as e:
    print(f"Terjadi kesalahan: {e}")