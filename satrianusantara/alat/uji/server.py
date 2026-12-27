# server.py - sajikan game di http://127.0.0.1:8123 untuk diuji: python3 alat/uji/server.py &
import http.server, os
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..')
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=R, **k)
    def log_message(s, *a): pass
    def end_headers(s): s.send_header('Cache-Control', 'no-store'); super().end_headers()
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript', '.glb': 'model/gltf-binary'}
http.server.ThreadingHTTPServer(('127.0.0.1', 8123), H).serve_forever()
