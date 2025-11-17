import tkinter as tk
from tkinter import messagebox
import sqlite3

# Fungsi untuk membuat koneksi ke database SQLite dan membuat tabel jika belum ada
def create_table():
    conn = sqlite3.connect('nilai_siswa.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_siswa TEXT NOT NULL,
            biologi INTEGER NOT NULL,
            fisika INTEGER NOT NULL,
            inggris INTEGER NOT NULL,
            prediksi_fakultas TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Fungsi untuk menentukan prediksi fakultas berdasarkan nilai tertinggi
# Menambahkan kondisi nilai berbeda: nilai harus >= 70 untuk dianggap sebagai pilihan utama
def predict_fakultas(biologi, fisika, inggris):
    if biologi >= 70 and biologi >= fisika and biologi >= inggris:
        return "Kedokteran"
    elif fisika >= 70 and fisika >= biologi and fisika >= inggris:
        return "Teknik"
    elif inggris >= 70 and inggris >= biologi and inggris >= fisika:
        return "Bahasa"
    else:
        return "Tidak memenuhi syarat (nilai tertinggi < 70)"

# Fungsi untuk submit data
def submit_data():
    nama = entry_nama.get()
    try:
        biologi = int(entry_biologi.get())
        fisika = int(entry_fisika.get())
        inggris = int(entry_inggris.get())
        
        if not nama:
            messagebox.showerror("Error", "Nama siswa tidak boleh kosong!")
            return
        
        prediksi = predict_fakultas(biologi, fisika, inggris)
        
        # Simpan ke database
        conn = sqlite3.connect('nilai_siswa.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
            VALUES (?, ?, ?, ?, ?)
        ''', (nama, biologi, fisika, inggris, prediksi))
        conn.commit()
        conn.close()
        
        messagebox.showinfo("Sukses", f"Data berhasil disimpan!\nPrediksi Fakultas: {prediksi}")
        
        # Clear entries
        entry_nama.delete(0, tk.END)
        entry_biologi.delete(0, tk.END)
        entry_fisika.delete(0, tk.END)
        entry_inggris.delete(0, tk.END)
        
    except ValueError:
        messagebox.showerror("Error", "Nilai harus berupa angka!")

# Membuat tabel saat aplikasi dimulai
create_table()

# Membuat GUI dengan Tkinter
root = tk.Tk()
root.title("Prediksi Fakultas Siswa")
root.geometry("400x300")

# Label dan Entry untuk Nama Siswa
label_nama = tk.Label(root, text="Nama Siswa:")
label_nama.pack(pady=5)
entry_nama = tk.Entry(root)
entry_nama.pack(pady=5)

# Label dan Entry untuk Biologi
label_biologi = tk.Label(root, text="Nilai Biologi:")
label_biologi.pack(pady=5)
entry_biologi = tk.Entry(root)
entry_biologi.pack(pady=5)

# Label dan Entry untuk Fisika
label_fisika = tk.Label(root, text="Nilai Fisika:")
label_fisika.pack(pady=5)
entry_fisika = tk.Entry(root)
entry_fisika.pack(pady=5)

# Label dan Entry untuk Inggris
label_inggris = tk.Label(root, text="Nilai Inggris:")
label_inggris.pack(pady=5)
entry_inggris = tk.Entry(root)
entry_inggris.pack(pady=5)

# Button Submit
button_submit = tk.Button(root, text="Submit", command=submit_data)
button_submit.pack(pady=20)

# Menjalankan aplikasi
root.mainloop()