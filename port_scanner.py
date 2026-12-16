import socket
from concurrent.futures import ThreadPoolExecutor

def scan_port(target_ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1.0)
            result = s.connect_ex((target_ip, port))
            if result == 0:
                try:
                    s.send(b"HEAD / HTTP/1.0\r\n\r\n")
                    banner = s.recv(1024).decode(errors="ignore").strip().splitlines()[0]
                except Exception:
                    banner = "Service active (no banner returned)"
                return f"[OPEN] Port {port:<5} -> {banner}"
    except Exception:
        pass
    return None

def run_scanner(target_host, start_port=1, end_port=1024):
    target_ip = socket.gethostbyname(target_host)
    print(f"Scanning {target_host} ({target_ip}) on ports {start_port}-{end_port}...\n")
    with ThreadPoolExecutor(max_workers=50) as executor:
        futures = [executor.submit(scan_port, target_ip, port) for port in range(start_port, end_port + 1)]
        for future in futures:
            output = future.result()
            if output:
                print(output)
    print("\nScan complete.")

if __name__ == "__main__":
    run_scanner("127.0.0.1", 1, 1024)

