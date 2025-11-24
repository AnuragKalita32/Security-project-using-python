import socket
from contextlib import closing




def scan_port(host: str, port: int, timeout: float = 0.5) -> bool:
    try:
        with closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as s:
            s.settimeout(timeout)
            result = s.connect_ex((host, port))
            return result == 0
    except Exception:
        return False




def interactive_port_scan():
    target = input("Enter IP or hostname to scan (e.g. 127.0.0.1): ").strip()
    try:
        start = int(input("Start port (e.g. 1): ").strip())
        end = int(input("End port (e.g. 1024): ").strip())
    except ValueError:
        print("Invalid port range. Using default 1-1024")
        start, end = 1, 1024


    if end - start > 1000:
        confirm = input("You requested a large range (>1000). Continue? (y/N): ").strip().lower()
    if confirm != 'y':
        print("Aborted large scan.")
        return


    print(f"Scanning {target} from {start} to {end} ...")
    open_ports = []
    for port in range(start, end + 1):
        if scan_port(target, port):
            open_ports.append(port)
            print(f" [OPEN] {port}")
    if not open_ports:
        print("No open ports found in range.")
    else:
        print("Open ports:", ", ".join(map(str, open_ports)))




if __name__ == '__main__':
    interactive_port_scan()