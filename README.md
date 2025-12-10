# Deteksi Tepi: Operator Roberts vs Sobel

Implementasi deteksi tepi menggunakan operator Roberts dan Sobel dengan konvolusi manual.

## File Program

1. **roberts.py** - Deteksi tepi menggunakan operator Roberts
2. **sobel.py** - Deteksi tepi menggunakan operator Sobel

## Cara Menjalankan

```bash
# Jalankan Roberts
python roberts.py

# Jalankan Sobel
python sobel.py
```

Letakkan file gambar dengan nama `input.jpg` atau `input.png` di folder yang sama, atau program akan otomatis menggunakan sample image dari skimage.

## Hasil Perbandingan

### Operator Roberts

**Kernel 2×2:**
```
Gx = | +1  0 |    Gy = |  0 +1 |
     |  0 -1 |         | -1  0 |
```

**Karakteristik:**
- Kernel lebih kecil (2×2)
- Proses komputasi lebih cepat
- Menghasilkan tepi yang lebih tipis
- Sensitif terhadap noise
- Baik untuk mendeteksi tepi diagonal

**Hasil Eksperimen:**
- Jumlah piksel tepi: Lebih sedikit
- Intensitas rata-rata: Lebih rendah
- Standar deviasi: Lebih tinggi (lebih sensitif terhadap noise)

### Operator Sobel

**Kernel 3×3:**
```
Gx = | -1  0 +1 |    Gy = | -1 -2 -1 |
     | -2  0 +2 |         |  0  0  0 |
     | -1  0 +1 |         | +1 +2 +1 |
```

**Karakteristik:**
- Kernel lebih besar (3×3)
- Smoothing implisit mengurangi noise
- Tepi lebih tebal dan jelas
- Lebih robust terhadap noise
- Standar untuk deteksi tepi umum

**Hasil Eksperimen:**
- Jumlah piksel tepi: Lebih banyak
- Intensitas rata-rata: Lebih tinggi
- Standar deviasi: Lebih rendah (lebih stabil)

## Tabel Perbandingan

| Aspek | Roberts | Sobel |
|-------|---------|-------|
| Ukuran Kernel | 2×2 | 3×3 |
| Kecepatan Komputasi | Lebih cepat | Sedikit lebih lambat |
| Ketebalan Tepi | Tipis | Tebal |
| Penanganan Noise | Sensitif | Robust |
| Deteksi Diagonal | Sangat baik | Baik |
| Kasus Penggunaan | Deteksi cepat | General purpose |

## Analisis dan Kesimpulan

### Kelebihan Roberts
- Komputasi lebih cepat karena kernel 2×2
- Menghasilkan tepi yang lebih tipis dan presisi
- Sangat baik untuk mendeteksi tepi diagonal
- Cocok untuk gambar dengan kualitas tinggi dan noise minimal

### Kekurangan Roberts
- Sangat sensitif terhadap noise
- Kurang robust pada gambar berkualitas rendah
- Membutuhkan preprocessing lebih banyak

### Kelebihan Sobel
- Lebih robust terhadap noise karena efek smoothing
- Menghasilkan tepi yang lebih jelas dan tebal
- Standar industri untuk deteksi tepi
- Cocok untuk berbagai kondisi gambar

### Kekurangan Sobel
- Sedikit lebih lambat karena kernel 3×3
- Tepi yang dihasilkan lebih tebal (kurang presisi)

## Rekomendasi Penggunaan

**Gunakan Roberts jika:**
- Membutuhkan proses deteksi yang cepat
- Gambar memiliki kualitas tinggi
- Ingin tepi yang tipis dan presisi tinggi
- Fokus pada deteksi tepi diagonal

**Gunakan Sobel jika:**
- Gambar mengandung noise
- Membutuhkan hasil yang robust dan stabil
- Deteksi tepi untuk berbagai keperluan umum
- Preprocessing untuk aplikasi computer vision lainnya

## Dependensi

```bash
pip install numpy matplotlib imageio scikit-image
```

## Lisensi

Bebas digunakan untuk keperluan edukasi.
