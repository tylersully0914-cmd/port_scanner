# Open Door (Port) Checker (`port_scanner.py`)

## Project Description
In physical security, you walk the perimeter of a building at night and check every door and window to make sure nothing was accidentally left unlocked. On a computer, those digital doors are called **ports**. 

This Python tool scans a computer's ports (1 through 1,024) to spot any open doors and peeks inside to see what software is running behind them—helping defenders find weak spots before attackers do.

## How It Works (In Plain English)
* **Checks Digital Doors (`socket`):** Knocks on each numbered port on your computer to see if it accepts a connection (meaning the door is open).
* **Fast Multi-Tasking (`ThreadPoolExecutor`):** Checks 50 ports at the exact same time instead of one by one, finishing a 1,024-port check in just a few seconds.
* **Reads the Software Name Tag (Banner Grabbing):** Whenever it finds an open port, it sends a quick request to see what program is sitting behind it.

## Safety & Authorization Rule
Only run this tool on your own computer (`127.0.0.1`) or test virtual machines you own. Never scan other people's networks or websites without written permission.

## How to Run It on Your Computer
1. Download `port_scanner.py` from this repository.
2. Open your **Terminal** (Mac) or **Command Prompt** (Windows) in the folder where you saved the file.
3. Run the script:
   ```bash
   python3 port_scanner.py
   ```

## Example Output
```text
Scanning 127.0.0.1 (127.0.0.1) on ports 1-1024...

[OPEN] Port 80    -> HTTP/1.0 200 OK
[OPEN] Port 443   -> Service active (no banner returned)

Scan complete.
```
*(Note: If all your computer's doors in ports 1–1,024 are locked tight, it will simply print `Scan complete.` with no open ports listed.)*

## Built By
**Tyler Jamar Sullivan**  
Computer Science Student @ Santa Monica College | IT Support Certified | Operational Security Background  
GitHub: [https://github.com](https://github.com) | Contact: tylersully0914@gmail.com
