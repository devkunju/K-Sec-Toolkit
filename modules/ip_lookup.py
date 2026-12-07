
import socket

def ip_information():

    print("\n===== K-SEC IP INFORMATION =====")

    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)

        print("\nNETWORK REPORT")
        print("------------------------------")

        print("Hostname:", hostname)
        print("Local IP:", local_ip)

        print("------------------------------")
        print("IP information retrieved!")

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    ip_information()
