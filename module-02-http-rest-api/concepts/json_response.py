from http.server import HTTPServer, BaseHTTPRequestHandler
import json

book = {"name": "Python", "price": 500}

# Dictionary to JSON string
data = json.dumps(book)
print(data)

# JSON string to dictionary
result = json.loads(data)
print(result["name"])

#json.load() - Reads JSON data from a file and converts it into a Python dictionary.
with open("student.json", "r") as file:
    data = json.load(file)

print(data["name"])

#json.loads()-reads json from a string
json_string = '{"name": "Alice", "age": 30}'
data = json.loads(json_string)
print(data["name"])

#Sending a json response from the server to the client
class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        book = {
            "id": 101,
            "name": "Python Basics",
            "price": 500
        }

        response = json.dumps(book).encode()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(response))
        self.end_headers()

        self.wfile.write(response)

    def do_POST(self):
        #getting size of incoming data
        content_length = int(self.headers["Content-Length"])

        #reading the request body data
        post_data = self.rfile.read(content_length)

        #converting the incoming byte data to python dictionary 
        data = json.loads(post_data.decode())

        response = {
            "message": "Data received successfully",
            "received_data": data
        }

        #send response to client
        response_bytes = json.dumps(response).encode()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(response_bytes))
        self.end_headers()

        self.wfile.write(response_bytes)


server = HTTPServer(("localhost", 8000), MyHandler)
server.serve_forever()