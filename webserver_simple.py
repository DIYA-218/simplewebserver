# Step 4: Import the necessary modules
from http.server import HTTPServer, BaseHTTPRequestHandler

# Step 1: HTML content creation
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

# Step 2 and 5: Webserver workflow - a custom request handler
class MyHandler(BaseHTTPRequestHandler):
    # Step 8: Serve the HTML pages
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

# Step 6: Start an HTTP server on a specific port (8000)
server = HTTPServer(("127.0.0.1", 8000), MyHandler)

# Step 9: Start the server and check for errors
print("Server running at http://127.0.0.1:8000")
server.serve_forever()