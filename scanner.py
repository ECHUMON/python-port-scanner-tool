
import socket
from concurrent.futures import ThreadPoolExecutor


# ---------------- COMMON SERVICES ----------------
COMMON_SERVICES = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    5432: "PostgreSQL",
    6379: "Redis",
    8080: "HTTP Alternate",
}


# ---------------- SERVICE DETECTION ----------------
def get_service_name(port):
    return COMMON_SERVICES.get(port, "Unknown")


# ---------------- SINGLE PORT SCAN ----------------
def scan_port(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            sock.connect((ip, port))

        status = "OPEN"

    except ConnectionRefusedError:
        status = "CLOSED"

    except socket.timeout:
        status = "FILTERED"

    except OSError as error:
        if getattr(error, "winerror", None) in (10051, 10065):
            status = "FILTERED"
        else:
            status = "ERROR"

    return {
        "Port": port,
        "Service": get_service_name(port),
        "Status": status
    }


# ---------------- MULTI-PORT SCAN ----------------
def scan_ports(ip, ports):
    with ThreadPoolExecutor(max_workers=50) as executor:
        results = list(
            executor.map(
                lambda port: scan_port(ip, port),
                ports
            )
        )

    return results
