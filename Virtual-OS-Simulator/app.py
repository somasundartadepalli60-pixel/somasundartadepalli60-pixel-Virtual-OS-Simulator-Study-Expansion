"""Local-only HTTP application, with isolated session history."""
import json, sqlite3, secrets, re
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from http.cookies import SimpleCookie
from engine import schedule,paging,banker,deadlock
ROOT=Path(__file__).parent
DB=ROOT/'local.sqlite3'
ENGINES={'schedule':schedule,'paging':paging,'banker':banker,'deadlock':deadlock}
def connect():
    db=sqlite3.connect(DB); db.execute('CREATE TABLE IF NOT EXISTS runs(id INTEGER PRIMARY KEY, owner TEXT NOT NULL, kind TEXT NOT NULL, result TEXT NOT NULL, created TEXT DEFAULT CURRENT_TIMESTAMP)'); return db
class Handler(BaseHTTPRequestHandler):
    def session(self):
        cookie=SimpleCookie(self.headers.get('Cookie','')); token=cookie.get('sid'); value=token.value if token else ''
        self.sid=value if re.fullmatch('[a-f0-9]{64}',value) else secrets.token_hex(32)
    def send_data(self,status,data,kind='application/json'):
        body=json.dumps(data).encode() if kind=='application/json' else data
        self.send_response(status); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(body))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.send_header('X-Frame-Options','DENY'); self.send_header('Content-Security-Policy',"default-src 'self'; object-src 'none'; frame-ancestors 'none'"); self.send_header('Set-Cookie',f'sid={self.sid}; HttpOnly; SameSite=Strict; Path=/'); self.end_headers(); self.wfile.write(body)
    def allowed(self):
        return self.headers.get('Host') in ('127.0.0.1:8000','localhost:8000')
    def do_GET(self):
        self.session()
        if not self.allowed(): return self.send_data(403,{'error':'Invalid host'})
        path=urlsplit(self.path).path
        assets={'/':('index.html','text/html; charset=utf-8'),'/app.js':('app.js','text/javascript'),'/style.css':('style.css','text/css')}
        if path in assets:
            file,kind=assets[path]; return self.send_data(200,(ROOT/'static'/file).read_bytes(),kind)
        if path=='/api/history':
            with connect() as db: rows=db.execute('SELECT id,kind,created FROM runs WHERE owner=? ORDER BY id DESC LIMIT 100',(self.sid,)).fetchall()
            return self.send_data(200,[dict(id=r[0],kind=r[1],created=r[2]) for r in rows])
        if re.fullmatch('/api/history/[0-9]{1,12}',path):
            with connect() as db: row=db.execute('SELECT result FROM runs WHERE owner=? AND id=?',(self.sid,int(path.rsplit('/',1)[1]))).fetchone()
            return self.send_data(200,json.loads(row[0])) if row else self.send_data(404,{'error':'Not found'})
        self.send_data(404,{'error':'Not found'})
    def do_POST(self):
        self.session()
        if not self.allowed() or self.headers.get('Origin') not in (None,'http://'+self.headers.get('Host','')): return self.send_data(403,{'error':'Invalid origin'})
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=65536: raise ValueError('Invalid request size')
            if self.headers.get_content_type()!='application/json': raise ValueError('JSON required')
            data=json.loads(self.rfile.read(size)); kind=self.path.removeprefix('/api/run/')
            if kind not in ENGINES or not isinstance(data,dict): raise ValueError('Invalid simulation')
            result=ENGINES[kind](**data)
            with connect() as db: db.execute('INSERT INTO runs(owner,kind,result) VALUES(?,?,?)',(self.sid,kind,json.dumps(result)))
            self.send_data(200,result)
        except (ValueError,TypeError,AttributeError,KeyError,OverflowError): self.send_data(400,{'error':'Invalid simulation parameters'})
# Extend the established server with an isolated experiment workbench.
from study.http import attach
from study_modes import MODES as STUDY_MODES
import os as _study_os

Handler = attach(Handler, STUDY_MODES, ROOT,
                 Path(_study_os.environ.get('STUDY_DB', str(ROOT / 'studies.sqlite3'))))

if __name__=='__main__':
    print('Open http://127.0.0.1:8000'); ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
