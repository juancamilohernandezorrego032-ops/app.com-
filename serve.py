#!/usr/bin/env python3
"""
serve.py — Servidor HTTP simple para previsualizar el proyecto

Uso:
  python serve.py            # levanta en http://localhost:5500
  python serve.py 8000       # levanta en http://localhost:8000
  python serve.py --port 3000

Abre automáticamente el navegador en la URL.
"""
import http.server
import socketserver
import sys
import webbrowser
from pathlib import Path

DEFAULT_PORT = 5500
HOST = '127.0.0.1'

def main():
    port = DEFAULT_PORT
    # permitir pasar puerto como primer argumento o --port
    if len(sys.argv) > 1:
        try:
            if sys.argv[1] in ('--port', '-p') and len(sys.argv) > 2:
                port = int(sys.argv[2])
            else:
                port = int(sys.argv[1])
        except Exception:
            print('Puerto inválido, usando', DEFAULT_PORT)
            port = DEFAULT_PORT

    web_dir = Path(__file__).parent.resolve()
    handler = http.server.SimpleHTTPRequestHandler

    try:
        with socketserver.TCPServer((HOST, port), handler) as httpd:
            url = f'http://{HOST}:{port}/'
            print(f'Sirviendo {web_dir} en {url}')
            try:
                webbrowser.open_new_tab(url)
            except Exception:
                pass
            print('Presiona Ctrl+C para detener...')
            httpd.serve_forever()
    except OSError as e:
        print('No se puede iniciar el servidor:', e)

if __name__ == '__main__':
    main()
