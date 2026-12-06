# 🌌 Sistem Tata Surya 2D – Grafika Komputer

## 1. Deskripsi Proyek

**Sistem Tata Surya 2D** merupakan proyek animasi grafika komputer menggunakan bahasa pemrograman Python dan library Pygame. Program ini menampilkan visualisasi tata surya yang terdiri dari Matahari, delapan planet, orbit planet, bintang-bintang, serta komet yang bergerak secara dinamis.

Tujuan proyek ini adalah menerapkan konsep dasar grafika komputer, khususnya algoritma pembentukan objek 2D, transformasi geometri, dan teknik animasi untuk menghasilkan simulasi pergerakan benda langit secara sederhana.

# 2d-solar-system
Middle asessment 5 of computer science subject python grapich

## 2. Konsep Grafika Komputer yang Digunakan

Beberapa konsep grafika komputer yang diterapkan dalam proyek ini meliputi:

- **Grafika 2D:** Membentuk objek visual berupa Matahari, planet, orbit, bintang, dan komet.
- **Algoritma DDA:** Digunakan untuk menggambar garis, termasuk bagian ekor komet.
- **Algoritma Bresenham:** Digunakan untuk menggambar garis dan membentuk poligon komet.
- **Algoritma Midpoint Circle:** Digunakan untuk menggambar lingkaran planet, Matahari, dan orbit.
- **Sistem Koordinat Kartesius:** Digunakan untuk menentukan posisi setiap objek pada layar.
- **Matriks Transformasi 3×3:** Digunakan untuk mengatur perubahan posisi dan orientasi objek.

## 3. Transformasi dan Teknik Animasi

Proyek ini menerapkan beberapa transformasi geometri, yaitu:

- **Translasi:** Memindahkan posisi objek berdasarkan koordinat tertentu, seperti menempatkan planet dan komet pada layar.
- **Rotasi:** Memutar posisi planet terhadap pusat Matahari sehingga menghasilkan gerakan orbit.
- **Scaling:** Mengubah ukuran objek, khususnya bentuk komet.
- **Refleksi:** Membalik bentuk objek terhadap sumbu Y.

Teknik animasi yang diterapkan:

- **Animasi Pergerakan Planet:** Setiap planet bergerak mengelilingi Matahari berdasarkan radius orbit dan kecepatan sudut yang berbeda.
- **Animasi Komet:** Komet bergerak mengikuti lintasan menggunakan fungsi sinus dan cosinus berdasarkan waktu.
- **Efek Glow:** Memberikan efek cahaya pada Matahari, planet, dan komet.
- **Frame Animation:** Memperbarui posisi objek secara berulang menggunakan game loop dengan target 60 FPS.

## 4. Library yang Digunakan

| Library | Fungsi |
|---|---|
| `pygame` | Membuat jendela aplikasi, menggambar objek, mengatur animasi, dan menangani event. |
| `math` | Menghitung rotasi, sinus, cosinus, dan konversi sudut. |
| `random` | Menghasilkan posisi awal planet dan posisi bintang secara acak. |
| `sys` | Mengatur proses keluar dari program. |

## 5. Cara Menjalankan Program

Pastikan Python sudah terinstal pada komputer.

**Langkah 1. Clone repository**

```bash
git clone https://github.com/username/nama-repository.git
```

**Langkah 2. Masuk ke folder proyek**

```bash
cd nama-repository
```

**Langkah 3. Instal library Pygame**

```bash
pip install pygame
```

**Langkah 4. Jalankan program**

```bash
python nama_file.py
```

**Langkah 5. Menjalankan animasi**

Setelah program dijalankan, jendela animasi Sistem Tata Surya 2D akan muncul. Untuk menghentikan program, klik tombol **Close (X)** pada jendela aplikasi.

---

## 6. Hasil Program

Program menampilkan simulasi tata surya 2D dengan delapan planet yang bergerak mengelilingi Matahari, dilengkapi orbit, latar belakang bintang, efek cahaya, dan animasi komet.
<img width="1366" height="907" alt="image" src="https://github.com/user-attachments/assets/66a042df-4539-4246-9331-e4fc8233c609" />
## 7. Teknologi

- Python
- Pygame
- Computer Graphics
- 2D Geometric Transformation
- DDA Algorithm
- Bresenham Algorithm
- Midpoint Circle Algorithm

---

**Catatan:** Proyek ini dibuat sebagai implementasi pembelajaran mata kuliah Grafika Komputer untuk memahami algoritma pembentukan objek 2D, transformasi geometri, dan animasi menggunakan Python.
