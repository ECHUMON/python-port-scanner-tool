
import socket
import errno
from concurrent.futures import ThreadPoolExecutor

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


def get_service_name(port):
    return COMMON_SERVICES.get(port, "Unknown")


def scan_port(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect_ex((ip, port))

        if result == 0:
            status = "OPEN"
        elif result == errno.ECONNREFUSED:
            status = "CLOSED"
        elif result in (
            errno.ETIMEDOUT,
            errno.EHOSTUNREACH,
            errno.ENETUNREACH
        ):
            status = "FILTERED"
        else:
            status = "ERROR"

        return {
            "Port": port,
            "Service": get_service_name(port),
            "Status": status
        }

    except socket.timeout:
        status = "FILTERED"
    except OSError:
        status = "ERROR"

    return {
        "Port": port,
        "Service": get_service_name(port),
        "Status": status
    }


def scan_ports(ip, ports):
    with ThreadPoolExecutor(max_workers=50) as executor:
        results = list(
            executor.map(lambda port: scan_port(ip, port), ports)
        )

    return results
