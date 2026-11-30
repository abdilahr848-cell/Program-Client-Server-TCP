# Program Echo Client-Server TCP

## Deskripsi
Program ini merupakan aplikasi komunikasi client-server sederhana menggunakan bahasa Python dan protokol TCP.

Client mengirimkan pesan kepada server, kemudian server mengirimkan kembali pesan tersebut sebagai balasan (echo).

## Teknologi
- Bahasa pemrograman: Python
- Protokol transport: TCP
- Library: socket
- Port: 5000

## File Program
- server.py: menjalankan layanan server.
- client.py: menghubungkan client ke server.
- README.md: dokumentasi program.

## Cara Menjalankan
1. Buka terminal pertama dan jalankan:
   python server.py
2. Buka terminal kedua dan jalankan:
   python client.py
3. Masukkan pesan pada terminal client.
4. Server akan menerima pesan dan mengirimkan kembali balasan.
5. Ketik keluar untuk mengakhiri koneksi.

## Pengujian
Program telah diuji menggunakan komputer yang sama dengan alamat loopback 127.0.0.1 dan port 5000.

## Hasil
Client berhasil terhubung ke server, mengirim pesan, dan menerima balasan melalui protokol TCP.