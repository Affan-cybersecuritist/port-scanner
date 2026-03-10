import socket

# Ask user for target
target = input("Enter target website or IP: ")

# Convert website name to IP address
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid website or IP address")
    exit()

print("\nScanning target:", target_ip)
print("-" * 40)

# Scan first 1024 ports
for port in range(1, 1025):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.1)

    result = s.connect_ex((target_ip, port))

    if result == 0:
        print(f"Port {port} is OPEN")

    s.close()

print("\nScan completed.")