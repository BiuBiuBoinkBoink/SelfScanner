import socket

def grab_banner(target_ip, port):
    try:
        # 1. Create the socket
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2) # Don't wait forever
        
        # 2. Connect to the target
        print(f"[*] Connecting to {target_ip}:{port}...")
        s.connect((target_ip, port))
        
        # 3. Receive data (The "Banner")
        # .recv(1024) means "read up to 1024 bytes of data"
        banner = s.recv(1024)
        
        # 4. cleanup
        s.close()
        
        # 5. Decode and Print
        print(f"[+] BANNER FOUND: {banner.decode().strip()}")

    except Exception as e:
        print(f"[-] Could not grab banner: {e}")

# --- CONFIGURATION ---
target = "scanme.nmap.org"
target_ip = socket.gethostbyname(target)

# We know Port 22 is open from your previous scan
grab_banner(target_ip, 22)