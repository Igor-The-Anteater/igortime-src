"""Chiede alla pagina dentro l'app (solo versione di prova) il valore di un'espressione."""
import base64, json, os, socket, struct, sys, urllib.request
u = next(t for t in json.load(urllib.request.urlopen('http://127.0.0.1:9333/json', timeout=10)) if t['type'] == 'page')['webSocketDebuggerUrl']
s = socket.create_connection(('127.0.0.1', 9333), 20)
s.sendall(f"GET {u[u.index('/devtools'):]} HTTP/1.1\r\nHost: 127.0.0.1\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {base64.b64encode(os.urandom(16)).decode()}\r\nSec-WebSocket-Version: 13\r\n\r\n".encode())
b = b''
while b'\r\n\r\n' not in b: b += s.recv(4096)
b = b.split(b'\r\n\r\n', 1)[1]
m = json.dumps({'id': 1, 'method': 'Runtime.evaluate', 'params': {'expression': sys.argv[1], 'returnByValue': True}}).encode()
k = os.urandom(4); s.sendall(b'\x81' + (bytes([0x80 | len(m)]) if len(m) < 126 else b'\xfe' + struct.pack('>H', len(m))) + k + bytes(c ^ k[i % 4] for i, c in enumerate(m)))
def need(n):
    global b
    while len(b) < n: b += s.recv(65536)
while True:
    need(2); n = b[1] & 127; o = 2
    if n == 126: need(4); n = struct.unpack('>H', b[2:4])[0]; o = 4
    elif n == 127: need(10); n = struct.unpack('>Q', b[2:10])[0]; o = 10
    need(o + n); r = json.loads(b[o:o+n]); b = b[o+n:]
    if r.get('id') == 1: x = r['result']; print(x.get('exceptionDetails', {}).get('exception', {}).get('description') or x['result'].get('value')); break
