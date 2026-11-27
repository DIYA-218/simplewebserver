# EX01 Developing a Simple Webserver
## Date: 27.11.2026

## AIM:
To develop a simple webserver to serve html pages and display the Windows Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
from http.server import HTTPServer, BaseHTTPRequestHandler

html = """
<html>
<head><title>TCP/IP Protocol Suite</title></head>
<body>
    <h1>List of Protocols in TCP/IP Protocol Suite</h1>
    <p><b>Register Number:</b>26004900</p>
    <p><b>Name:</b>DIYA R</p>

    <h3>Application Layer</h3>
    <p>HTTP, HTTPS, FTP, SMTP, DNS, DHCP, Telnet, SSH</p>

    <h3>Transport Layer</h3>
    <p>TCP, UDP</p>

    <h3>Internet Layer</h3>
    <p>IP, ICMP, ARP, IGMP</p>

    <h3>Network Access Layer</h3>
    <p>Ethernet, Wi-Fi, PPP</p>
</body>
</html>
"""

class MyHandler(BaseHTTPRequestHandler):
    # Step 8: Serve the HTML pages
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

server = HTTPServer(("127.0.0.1", 8000), MyHandler)

print("Server running at http://127.0.0.1:8000")
server.serve_forever()


## OUTPUT:
![alt text](<Screenshot 2026-11-27 233319.png>)

![alt text](<Screenshot 2026-11-27 233402.png>)



## RESULT:
The program for implementing simple webserver is executed successfully.
