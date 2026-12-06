#!/usr/bin/env python3
"""连通性测试页服务器:静态页面 + /api/info 诊断接口,零依赖。"""
import json
import datetime
import http.server
import socketserver
import os
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
HERE = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=HERE, **kwargs)

    def do_GET(self):
        if self.path.split('?')[0] == '/api/info':
            body = json.dumps({
                'ok': True,
                'server_time': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'client_ip': self.client_address[0],
                'port': PORT,
                'path': self.path,
            }).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def log_message(self, fmt, *args):
        sys.stderr.write("[test-page] %s\n" % (fmt % args))


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == '__main__':
    print(f"测试页已启动: http://0.0.0.0:{PORT}  (目录: {HERE})")
    with Server(("0.0.0.0", PORT), Handler) as httpd:
        httpd.serve_forever()
