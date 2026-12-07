
import urllib.request
import urllib.error

def website_checker():

    print("\n===== K-SEC WEBSITE SECURITY CHECKER =====")

    website = input("Enter website (example.com): ").strip()

    if not website:
        print("Please enter a website.")
        return

    if not website.startswith(("https://", "http://")):
        website = "https://" + website

    print("\nChecking website...")

    try:
        request = urllib.request.Request(
            website,
            headers={"User-Agent": "K-Sec-Website-Checker/1.0"},
            method="GET"
        )

        try:
            response = urllib.request.urlopen(
                request, timeout=10
            )
        except urllib.error.HTTPError as error:
            response = error

        headers = response.headers

        print("\n===== SECURITY REPORT =====")
        print("Website:", website)
        print("Status Code:", response.status)

        if website.startswith("https://"):
            print("[PASS] HTTPS URL")
        else:
            print("[WARNING] HTTP URL - Not encrypted")

        security_headers = {
            "Strict-Transport-Security": "HSTS",
            "Content-Security-Policy": "CSP",
            "X-Frame-Options": "X-Frame-Options",
            "X-Content-Type-Options": "X-Content-Type-Options",
            "Referrer-Policy": "Referrer-Policy",
            "Permissions-Policy": "Permissions-Policy"
        }

        print("\n--- SECURITY HEADERS ---")

        for header, name in security_headers.items():

            if header in headers:
                print(f"[FOUND] {name}")
            else:
                print(f"[MISSING] {name}")

        print("\n===== CHECK COMPLETED =====")

        response.close()

    except Exception as error:
        print("\nWebsite check failed:", error)


if __name__ == "__main__":
    website_checker()
