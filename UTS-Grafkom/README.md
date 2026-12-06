# Animasi 2D "Pemandangan Pantai"

## Deskripsi dan Tujuan Animasi
Animasi 2D berupa pemandangan pantai: matahari berputar, awan dan burung
bergerak, serta perahu berlayar di laut lengkap dengan pantulannya.
Tujuannya menerapkan konsep dasar grafika komputer (algoritma garis,
lingkaran, poligon, dan transformasi geometri) dalam aplikasi Python.

## Konsep Grafika Komputer yang Digunakan
1. Sistem koordinat dan representasi objek 2D (titik, garis, piksel)
2. Algoritma garis DDA dan Bresenham
3. Algoritma lingkaran Midpoint dan poligon
4. Transformasi geometri 2D (matriks homogen 3x3)
5. Animasi 2D (FPS, timeline, pergerakan objek)
6. Layering, scene composition, dan Z-order

## Transformasi dan Teknik Animasi
| Transformasi | Penerapan |
|---|---|
| Translasi (utama) | Perahu, awan, dan burung bergerak melintasi layar |
| Rotasi | Sinar matahari berputar; perahu oleng |
| Scaling | Sinar matahari berdenyut; sayap burung mengepak |
| Refleksi | Pantulan perahu di permukaan air |

Teknik animasi: game loop dengan FPS 60, pergerakan berbasis delta time,
dan layering dengan Z-order.

## Library
- Python 3.9+
- Pygame (`pip install pygame`)

## Cara Menjalankan
```bash
git clone https://github.com/USERNAME/NAMA-REPO.git
cd NAMA-REPO
pip install pygame
python main.py
```
Kontrol: `SPASI` pause, `UP/DOWN` ubah FPS, `ESC` keluar.

## Pembuat
Nama: ...........
NIM : ...........
