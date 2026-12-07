
import socket

def port_scanner():

    print("\n===== K-SEC PORT SCANNER =====")

    target = "127.0.0.1"

    ports = [21, 22, 25, 53, 80, 443, 3306, 3389]

    print("Target:", target)
    print("Scanning selected local TCP ports...\n")

    for port in ports:

        client = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        client.settimeout(0.5)

        result = client.connect_ex((target, port))

        if result == 0:
            print(f"[OPEN] Port {port}")
        else:
            print(f"[CLOSED/FILTERED] Port {port}")

        client.close()

    print("\n===== SCAN COMPLETED =====")


if __name__ == "__main__":
    port_scanner()
