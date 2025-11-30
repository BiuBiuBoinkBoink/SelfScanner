import socket

def grab_http_banner(target_host, target_port=80):
    print(f"[*] Connecting to {target_host} on port {target_port}...")
    
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3)
        s.connect((target_host, target_port))

        # --- THE NEW PART: THE TRIGGER ---
        # We must construct a raw HTTP request.
        # \r\n = Enter key. We need a double enter at the end to say "I'm done typing".
        http_trigger = f"GET / HTTP/1.1\r\nHost: {target_host}\r\n\r\n"
        
        # Send the trigger (must encode string to bytes)
        print(f"[*] Sending HTTP Trigger...")
        s.send(http_trigger.encode())
        
        # Now we listen for the response
        response = s.recv(4096) # Grab a big chunk (4KB)
        s.close()

        # --- PARSING THE RESPONSE ---
        # The response will contain the HTML code AND the Headers.
        # We only want the top part (Headers).
        print("-" * 30)
        print(response.decode('utf-8', errors='ignore'))
        print("-" * 30)

    except Exception as e:
        print(f"[-] Error: {e}")

# --- CONFIGURATION ---
target = "scanme.nmap.org"
grab_http_banner(target)