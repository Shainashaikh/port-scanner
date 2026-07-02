# 🔍 Basic Network Port Scanner

A simple yet effective TCP port scanner built using Python's `socket` programming, designed to identify open ports on a target system within a user-defined IP and port range.

## 📌 Overview
This tool scans a given IP address across a specified range of ports and reports which ports are open. It was built to strengthen my understanding of networking fundamentals and how port scanning is used in cybersecurity reconnaissance.

## ⚙️ Features
- Scans a target IP across a custom port range
- Identifies open TCP ports
- Lightweight — no external dependencies beyond Python's standard library
- Simple command-line interface

## 🛠️ Tech Stack
- **Language:** Python 3
- **Core Library:** `socket`

## 🚀 How to Run
```bash
git clone https://github.com/Shainashaikh/port-scanner.git
cd port-scanner
python port_scanner.py
```
You will be prompted to enter:
1. Target IP address
2. Start port
3. End port

## 📋 Sample Output
```
Scanning target: 192.168.1.1
Port 22   -> OPEN
Port 80   -> OPEN
Port 443  -> OPEN
Scan complete. 3 open ports found.
```

## 🎯 What I Learned
- TCP/IP handshake and socket connections
- How attackers/security analysts use port scanning during reconnaissance
- Basics of building command-line security tools in Python

## 👩‍💻 Author
**Shaina Ismail Shaikh**
Computer Science & Engineering Graduate | Cyber Security Enthusiast
📧 shaina17shaikh@gmail.com
🔗 [LinkedIn](https://www.linkedin.com/in/shaina-shaikh-026866225)
