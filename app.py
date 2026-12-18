import dns.resolver
import socket
import json
import re
from datetime import datetime
from pathlib import Path

HISTORY_FILE = Path("history.json")

RECORD_TYPES = ["A", "AAAA", "MX", "NS", "CNAME", "TXT"]


def load_history():
    try:
        with HISTORY_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_history(history):
    with HISTORY_FILE.open("w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


def validate_domain(domain):
    domain = domain.strip().rstrip(".")

    if len(domain) > 253:
        return False

    pattern = r"^(?=.{1,253}$)(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}$"

    return bool(re.fullmatch(pattern, domain))


def get_ip_addresses(domain):
    print("\n=== IP ADDRESS LOOKUP ===")

    try:
        results = socket.getaddrinfo(
            domain,
            None,
            socket.AF_UNSPEC,
            socket.SOCK_STREAM
        )

        ipv4 = sorted({
            result[4][0]
            for result in results
            if result[0] == socket.AF_INET
        })

        ipv6 = sorted({
            result[4][0]
            for result in results
            if result[0] == socket.AF_INET6
        })

        print("\nIPv4 Addresses:")

        if ipv4:
            for address in ipv4:
                print(f"- {address}")
        else:
            print("No IPv4 address found.")

        print("\nIPv6 Addresses:")

        if ipv6:
            for address in ipv6:
                print(f"- {address}")
        else:
            print("No IPv6 address found.")

        return {
            "IPv4": ipv4,
            "IPv6": ipv6
        }

    except socket.gaierror:
        print("Unable to resolve IP address.")
        return {}


def lookup_dns_record(domain, record_type):
    print(f"\n=== {record_type} RECORD LOOKUP ===")

    try:
        answers = dns.resolver.resolve(
            domain,
            record_type,
            lifetime=5
        )

        results = []

        for answer in answers:
            if record_type == "MX":
                value = str(answer.exchange)
                value = f"Priority: {answer.preference}, Server: {value}"

            elif record_type == "TXT":
                value = answer.to_text()

            else:
                value = str(answer)

            results.append(value)
            print(f"- {value}")

        return results

    except dns.resolver.NXDOMAIN:
        print("Domain does not exist.")

    except dns.resolver.NoAnswer:
        print(f"No {record_type} record found.")

    except dns.resolver.NoNameservers:
        print("No DNS nameservers could answer the query.")

    except dns.exception.Timeout:
        print("DNS query timed out.")

    except Exception as error:
        print(f"Lookup error: {error}")

    return []


def perform_lookup():
    domain = input("\nEnter domain (example.com): ").strip().lower()

    if not validate_domain(domain):
        print("Invalid domain format.")
        return

    print(f"\nStarting DNS lookup for: {domain}")

    results = {
        "domain": domain,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "records": {}
    }

    results["records"]["IP Addresses"] = get_ip_addresses(domain)

    for record_type in RECORD_TYPES:
        results["records"][record_type] = lookup_dns_record(
            domain,
            record_type
        )

    history = load_history()
    history.append(results)
    save_history(history)

    print("\nDNS lookup completed and saved to history.")


def show_history():
    history = load_history()

    print("\n=== DNS LOOKUP HISTORY ===")

    if not history:
        print("No lookup history found.")
        return

    for index, item in enumerate(history, start=1):
        print(f"\n{index}. Domain: {item['domain']}")
        print(f"   Date: {item['timestamp']}")

        for record_type, values in item["records"].items():
            if record_type == "IP Addresses":
                print(f"   {record_type}: {values}")
            else:
                print(f"   {record_type}: {len(values)} result(s)")


def clear_history():
    history = load_history()

    if not history:
        print("\nHistory is already empty.")
        return

    confirm = input(
        "\nAre you sure you want to clear history? (y/n): "
    ).strip().lower()

    if confirm == "y":
        save_history([])
        print("History cleared successfully.")
    else:
        print("Operation cancelled.")


def main():
    while True:
        print("\n" + "=" * 40)
        print("          PYTHON DNS LOOKUP TOOL")
        print("=" * 40)
        print("1. DNS Lookup")
        print("2. View Lookup History")
        print("3. Clear Lookup History")
        print("4. Exit")
        print("=" * 40)

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            perform_lookup()

        elif choice == "2":
            show_history()

        elif choice == "3":
            clear_history()

        elif choice == "4":
            print("\nThank you for using DNS Lookup Tool!")
            break

        else:
            print("\nInvalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()