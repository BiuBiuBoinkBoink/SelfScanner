import socket
from datetime import datetime

def scan_target(target_ip, start_port, end_port):
    print(f"-" * 50)
    print(f"Scanning Target: {target_ip}")
    print(f"Time started: {str(datetime.now())}")
    print(f"-" * 50)

    try:
        # Loop through every port in the range you asked for
        for port in range(start_port, end_port + 1):
            
            # 1. Create a socket object (AF_INET = IPv4, SOCK_STREAM = TCP)
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            
            # 2. Set a timeout (speed up the scan)
            # If a port doesn't answer in 0.5 seconds, assume it's closed/filtered
            socket.setdefaulttimeout(0.5)
            
            # 3. Try to connect
            # connect_ex is like connect(), but returns an error code (0 = Success) instead of crashing
            result = s.connect_ex((target_ip, port))
            
            if result == 0:
                print(f"[+] Port {port} is OPEN")
            
            # 4. Close the socket (Cleanup)
            s.close()

    except KeyboardInterrupt:
        print("\nExiting program.")
    except socket.gaierror:
        print("Hostname could not be resolved.")
    except socket.error:
        print("Could not connect to server.")

# --- CONFIGURATION ---
target = "scanme.nmap.org" # A safe, legal test site provided by Nmap
# OR use your router IP: "192.168.1.1"

# Convert URL to IP if needed
target_ip = socket.gethostbyname(target)

# Scan ports 20 to 100 (Common ports like 21, 22, 53, 80)
scan_target(target_ip, 20, 100)