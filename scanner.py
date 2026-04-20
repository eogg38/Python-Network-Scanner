"""
Automated Network Scanner
Checks common network ports on a target IP address to verify security and accessibility.
"""
import socket

target_ip = "192.168.1.1"
ports_to_check = [22, 80, 443, 8080]

print(f"Scanning target: {target_ip}")

for port in ports_to_check:
    scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    scanner.settimeout(0.5)
    
    result = scanner.connect_ex((target_ip, port))
    
    if result == 0:
        print(f"Port {port}: OPEN")
    else:
        print(f"Port {port}: CLOSED")
        
    scanner.close()
