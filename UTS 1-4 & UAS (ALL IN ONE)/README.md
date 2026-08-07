# Berlin GIS Django

Project GIS Web berbasis Django + Leaflet.

## Fitur

1. Peta Berlin.
2. **10 kategori fasilitas**.
3. Setiap kategori memiliki **1 titik fasilitas**.
4. Semua titik fasilitas **tersimpan di database SQLite**, bukan hard-code di JavaScript.
5. Checkbox untuk menampilkan/menyembunyikan kategori.
6. Gambar Polygon.
7. Gambar Polyline.
8. Polygon dan Polyline tersimpan ke database.
9. Gambar tersimpan tetap muncul setelah halaman direfresh.
10. Gambar dapat dihapus.
11. Django Admin.

## Instalasi

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install:

```bash
pip install -r requirements.txt
```

Buat database:

```bash
python manage.py migrate
```

## Masukkan 10 fasilitas ke database

Jalankan:

```bash
python manage.py seed_facilities
```

Perintah ini akan otomatis memasukkan 10 fasilitas berikut:

- Rumah Sakit
- Sekolah
- Universitas
- Kantor Polisi
- Pemadam Kebakaran
- Taman
- Stasiun
- Bandara
- Museum
- Pasar

Jadi **tidak perlu memasukkan titik satu per satu lewat kode JavaScript**.

## Jalankan

```bash
python manage.py runserver
```

Buka:

```text
http://127.0.0.1:8000/
```

## Admin

Jika ingin mengelola titik fasilitas lewat admin:

```bash
python manage.py createsuperuser
```

Lalu:

```text
http://127.0.0.1:8000/admin/
```

## Struktur database

### Facility

Setiap titik fasilitas memiliki:

- `name`
- `category`
- `latitude`
- `longitude`

Contoh data:

```text
Charité
Rumah Sakit
52.5260
13.3777
```

### MapDrawing

Untuk gambar pengguna:

- `name`
- `drawing_type`
- `coordinates`
- `created_at`

`coordinates` menggunakan `JSONField`, sehingga koordinat polygon/polyline disimpan langsung di SQLite.


## Fitur warna Polygon / Polyline

Setiap gambar memiliki field `color` di database.

Pada daftar **Gambar Tersimpan**, tersedia color picker.
Ketika warna dipilih:
1. warna Polygon/Polyline langsung berubah;
2. warna dikirim ke API Django;
3. warna disimpan ke database SQLite;
4. setelah refresh, warna tetap digunakan.

Setelah update project, jalankan:

```bash
python manage.py migrate
```


### Catatan versi warna
Color picker sekarang memakai POST Django dengan CSRF token yang benar.
Warna disimpan pada field `MapDrawing.color`.
