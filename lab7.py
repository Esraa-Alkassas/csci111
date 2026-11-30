import socket
import time
SERVER_NAME = "192.168.137.245" # Raspberry Pi IP (or 127.0.0.1 if same device)
SERVER_PORT = 12000
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.settimeout(1.0) # 1 second timeout
for seq in range(10):
	send_time = time.time()
	message = f"PING {seq} {send_time}"
	try:
		client_socket.sendto(message.encode(), (SERVER_NAME, SERVER_PORT))
		data, _ = client_socket.recvfrom(1024)
		rtt = (time.time()- send_time) * 1000
		print(f"Reply {seq}: {data.decode().strip()} RTT = {rtt:.2f} ms")
	except socket.timeout:
		print(f"Request {seq} timed out (packet assumed lost)")
client_socket.close()