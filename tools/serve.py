import http.server,os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        return os.path.join(os.path.dirname(os.path.abspath(__file__)),'view.html') if p.startswith('/view.html') else super().translate_path(p)
    def end_headers(s): s.send_header('Cache-Control','no-store'); super().end_headers()
    def log_message(s,*a): pass
http.server.ThreadingHTTPServer(('',8098),H).serve_forever()
