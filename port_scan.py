import socket, threading, argparse

def scan_port(host, port, open_ports):
    try:
        s = socket.socket()
        s.settimeout(0.5)
        s.connect((host, port))
        open_ports.append(port)
        s.close()
    except:
        pass

def main():
    parser = argparse.ArgumentParser(description="Simple Port Scanner")
    parser.add_argument("host", help="Cible (IP ou domaine)")
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=1024)
    args = parser.parse_args()

    open_ports = []
    threads = []

    print(f"[*] Scan de {args.host} ({args.start}-{args.end})...")
    for port in range(args.start, args.end + 1):
        t = threading.Thread(target=scan_port, args=(args.host, port, open_ports))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print(f"\n[+] Ports ouverts : {sorted(open_ports)}")

if __name__ == "__main__":
    main()