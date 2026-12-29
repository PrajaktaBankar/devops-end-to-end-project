from http.server import BaseHTTPRequestHandler, HTTPServer

class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Hello from my DevOps Portfolio!")

server = HTTPServer(("0.0.0.0", 8080), AppHandler)

print("Application running on port 8080")
server.serve_forever()
