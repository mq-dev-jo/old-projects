#!/usr/bin/env python3
# Simple Network Scanner - Learning Project
# Author: Mohammad Qarashah | Irbid, Jordan
# Date: 2021

import socket
import subprocess

def ping_host(host):
    result = subprocess.run(
        ["ping", "-c", "1", host],
        capture_output=True, text=True
    )
    return result.returncode == 0

def scan_port(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((host, port))
    sock.close()
    return result == 0

if __name__ == "__main__":
    target = "192.168.1.1"
    ports = [22, 80, 443, 8080, 3306]
    for port in ports:
        status = "OPEN" if scan_port(target, port) else "CLOSED"
        print(f"Port {port}: {status}")
