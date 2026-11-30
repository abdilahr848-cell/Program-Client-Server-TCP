import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((HOST, PORT))

    print("==============================")
    print("         ECHO CLIENT")
    print("==============================")
    print("Berhasil terhubung ke server!")
    print("Ketik 'keluar' untuk berhenti.")

    while True:
        pesan = input("\nMasukkan pesan: ")

        client.sendall(pesan.encode("utf-8"))

        balasan = client.recv(1024)

        print("Balasan server:", balasan.decode("utf-8"))

        if pesan.lower() == "keluar":
            break

finally:
    client.close()
    print("Koneksi client ditutup.")