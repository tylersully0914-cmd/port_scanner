# port_scanner.py
# Multi-Threaded Network Port Scanner & Banner Grabber

## Overview
Defenders audit networks to identify open ports and exposed services before attackers can exploit them. This Python tool scans a target host across a specified port range using multi-threading for speed and performs service banner grabbing to enumerate running software.

## How It Works
- **TCP 3-Way Handshake (`socket.connect_ex`):** Tests whether target ports accept TCP connections (`0` indicates an open port).
- **Concurrency (`ThreadPoolExecutor`):** Runs 50 worker threads simultaneously so scanning 1,024 ports completes in seconds rather than minutes.
- **Service Banner Grabbing:** Sends a lightweight HTTP `HEAD` probe to open ports to capture server response headers and identify active services.

## Disclaimer
This tool is built for educational purposes and authorized defensive auditing only. Only scan systems you own or have explicit written permission to test (such as `127.0.0.1` or local lab virtual machines).

## How to Run
1. Clone this repository or download `port_scanner.py`.
2. Open your terminal and run:
   ```bash
   python3 port_scanner.py
   ```

## Author
**Tyler Jamar Sullivan** — Computer Science Student @ Santa Monica College | Operational Security & IT Support Background
