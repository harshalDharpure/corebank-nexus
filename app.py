from http.server import ThreadingHTTPServer
from pathlib import Path
from api.demo import handler as DemoHandler

class Handler(DemoHandler):
    def do_GET(self):
        if self.path != '/':
            return self.send_error(404)
        body = Path(__file__).with_name('index.html').read_bytes()
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != '/api/demo':
            return self.send_error(404)
        super().do_POST()

if __name__ == '__main__':
    print('CoreBank Nexus local demo: http://127.0.0.1:8005', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 8005), Handler).serve_forever()
