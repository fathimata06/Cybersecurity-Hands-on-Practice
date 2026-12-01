# Week 3 - Day 6: Nmap Port Scanning

## Objective
To understand port scanning and learn how to identify open ports using Nmap.

## Topics Covered
- Introduction to Nmap.
- TCP port scanning.
- Scanning specific ports.
- Scanning all TCP ports.
- Understanding port states.
- Understanding scan timing and retransmission warnings.

## Practical Work
- Scanned localhost on port 8080.
- Performed a full TCP port scan on scanme.nmap.org.
- Used different Nmap options and compared the results.
- Observed scan duration and retransmission warnings.

## Commands Used

```bash
nmap -p 8080 127.0.0.1
```

```bash
sudo nmap -p- -T4 scanme.nmap.org
```

```bash
nmap -p- scanme.nmap.org
```

## Deliverable
- Day 6 Nmap port scanning practical report (PDF).

## Tools Used
- Kali Linux
- Nmap

## Outcome
Learned how to perform port scans using Nmap and interpret basic scan results.
