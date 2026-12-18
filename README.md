# Python DNS Lookup Tool

A simple DNS lookup tool built with Python. This application retrieves DNS records and IP addresses from a given domain.

## Features

- IP Address Lookup (IPv4 and IPv6)
- A Record Lookup
- AAAA Record Lookup
- MX Record Lookup
- NS Record Lookup
- CNAME Record Lookup
- TXT Record Lookup
- DNS Lookup History
- Clear Lookup History
- Domain Input Validation
- JSON-based History Storage

## Requirements

- Python 3.x
- dnspython

## Installation

Clone this repository:

```bash
git clone https://github.com/pradipta-web/python-dns-lookup-tool.git
```

Navigate to the project directory:

```bash
cd python-dns-lookup-tool
```

Install dependencies:

```bash
py -m pip install -r requirements.txt
```

## Usage

Run the application:

```bash
py app.py
```

Enter a domain name, such as:

```text
google.com
```

The application will retrieve available DNS records and display the results.

## Project Structure

```text
python-dns-lookup-tool/
├── app.py
├── history.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies Used

- Python
- Socket
- DNSPython
- JSON
- Datetime

## License

This project is open-source and available under the MIT License.

## Author

**Kinervaaa**