import socket

HOST = "0.0.0.0"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen(5)

print("================================")
print("       ECHO SERVER AKTIF")
print("================================")
print("Menunggu koneksi dari client...", flush=True)

while True:
    conn, addr = server.accept()

    print("Client terhubung:", addr)

    with conn:
        while True:
            data = conn.recv(1024)

            if not data:
                break

            pesan = data.decode("utf-8")

            print("Pesan diterima:", pesan)

            conn.sendall(data)

            if pesan.lower() == "keluar":
                break

    print("Koneksi client ditutup.")