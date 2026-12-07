
import socket

def dns_lookup():

    print("\n===== K-SEC DNS LOOKUP =====")

    domain = input("Enter domain name: ").strip()

    if not domain:
        print("Please enter a domain.")
        return

    try:
        results = socket.getaddrinfo(
            domain,
            None,
            socket.AF_UNSPEC,
            socket.SOCK_STREAM
        )

        print("\n===== DNS REPORT =====")
        print("Domain:", domain)

        addresses = sorted({
            result[4][0] for result in results
        })

        for address in addresses:
            print("IP Address:", address)

        print("\nDNS lookup completed!")

    except socket.gaierror:
        print("DNS lookup failed. Check the domain.")

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    dns_lookup()
