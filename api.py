import urllib.parse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer



# In-memory database
# moto taxi riders
riders = [
    {"id": 1, "name": "James", "location": "Nyamirambo", "is_available": True},
    {"id": 2, "name": "Bob", "location": "Remera", "is_available": False},
    {"id": 3, "name": "Charlie", "location": "Kicukiro", "is_available": True},
    {"id": 4, "name": "David", "location": "KCC", "is_available": True},
    {"id": 5, "name": "Eve", "location": "Nyabugogo", "is_available": True},
    {"id": 6, "name": "Frank", "location": "Downtown", "is_available": False},
    {"id": 7, "name": "Graham", "location": "Kanombe", "is_available": True},
    {"id": 8, "name": "Hannah", "location": "Kimironko", "is_available": True}
]


class APIHandler(BaseHTTPRequestHandler):
    def _send_response(self, status_code, data):
        self.send_response(status_code)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))

    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path

        if path == '/':
            self._send_response(200, {"message": "Moto Taxi API"})
        elif path == '/riders':
            self._send_response(200, riders)

        elif path.startswith('/riders/'):
            route_part = path.split('/')[-1]
            if route_part == 'available':
                available_riders = [rider for rider in riders if rider['is_available']]
                self._send_response(200, available_riders)
            else:
                rider_id = int(route_part)
                rider = next((rider for rider in riders if rider['id'] == rider_id), None)
                if rider:
                    self._send_response(200, rider)
                else:
                    self._send_response(404, {"message": "Rider not found"})

        elif path == '/health':
            self._send_response(200, {"status": "OK"})
        else:
            self._send_response(404, {"message": "Not Found"})


if __name__ == '__main__':
    server = HTTPServer(('localhost', 8888), APIHandler)
    print('Starting server, use <Ctrl-C> to stop')
    server.serve_forever()