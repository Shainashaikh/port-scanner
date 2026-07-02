"""
Basic Network Port Scanner
----------------------------
A simple TCP port scanner built with Python's socket module.
Scans a target IP across a user-defined port range and reports open ports.

Author: Shaina Ismail Shaikh
"""

import socket
import sys
from datetime import datetime


def scan_port(target_ip, port, timeout=0.5):
    """Attempt to connect to a single port. Returns True if open."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((target_ip, port))
        sock.close()
        return result == 0
    except socket.error:
        return False


def scan_range(target_ip, start_port, end_port):
    """Scan a range of ports on the target IP and print results."""
    print(f"\nScanning target: {target_ip}")
    print(f"Port range: {start_port}-{end_port}")
    print(f"Started at: {datetime.now()}\n")

    open_ports = []
    try:
        for port in range(start_port, end_port + 1):
            if scan_port(target_ip, port):
                print(f"Port {port:<5} -> OPEN")
                open_ports.append(port)
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")
        sys.exit()

    print(f"\nScan complete. {len(open_ports)} open port(s) found.")
    if open_ports:
        print(f"Open ports: {open_ports}")
    return open_ports


def main():
    print("=== Basic Network Port Scanner ===")
    target_ip = input("Enter target IP address: ").strip()

    try:
        # Resolve hostname if a domain name is entered instead of an IP
        target_ip = socket.gethostbyname(target_ip)
    except socket.gaierror:
        print("[!] Hostname could not be resolved.")
        sys.exit()

    try:
        start_port = int(input("Enter start port: ").strip())
        end_port = int(input("Enter end port: ").strip())
    except ValueError:
        print("[!] Please enter valid port numbers.")
        sys.exit()

    if start_port < 1 or end_port > 65535 or start_port > end_port:
        print("[!] Invalid port range. Ports must be between 1-65535.")
        sys.exit()

    scan_range(target_ip, start_port, end_port)


if __name__ == "__main__":
    main()
