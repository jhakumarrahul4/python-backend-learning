#HTTPServer - Creates and runs the HTTP server
#BaseHTTPRequestHandler - Handles the incoming HTTP requests
#content_length - The length of the incoming request body
#post_data - The data sent in the POST request.We passed content_length to read the exact number of bytes from the request body.
#wfile.write() - Writes the response back to the client. We encode the response string to bytes before sending it back.

from http.server import HTTPServer,BaseHTTPRequestHandler

#Get request

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type','text/html')
        self.end_headers()
        self.wfile.write(b'Hello, World!')
    
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        self.send_response(200)
        self.send_header('Content-type','text/html')
        self.end_headers()
        response = f'Received POST data: {post_data.decode()}'
        self.wfile.write(response.encode())

    def do_PUT(self):
        content_length = int(self.headers['Content-Length'])
        put_data = self.rfile.read(content_length)
        self.send_response(200)
        self.send_header('Content-type','text/html')
        self.end_headers()
        response = f'Received PUT data: {put_data.decode()}'
        self.wfile.write(response.encode())

    def do_DELETE(self):
        self.send_response(200)
        self.send_header('Content-type','text/html')
        self.end_headers()
        self.wfile.write(b'Received DELETE request')

server = HTTPServer(('localhost', 8000), MyHandler)
print("Server is running on http://localhost:8000")
server.serve_forever()





