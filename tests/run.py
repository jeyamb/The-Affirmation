"""Run the app's self-test in headless Microsoft Edge or Chrome.

Usage (from the project folder):  python tests/run.py
Prints each check and exits with code 1 if anything failed.
"""
import functools, html, http.server, os, re, shutil, subprocess, sys, threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANDIDATES = [
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    shutil.which('msedge') or '', shutil.which('google-chrome') or '', shutil.which('chromium') or '',
]
browser = next((c for c in CANDIDATES if c and os.path.exists(c)), None)
if not browser:
    sys.exit('No Edge or Chrome found.')

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

class Server(http.server.ThreadingHTTPServer):
    def handle_error(self, *a): pass   # browser cancelling downloads is not a failure

server = Server(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{server.server_address[1]}/tests/test.html'

out = subprocess.run([browser, '--headless=new', '--disable-gpu', '--no-first-run',
                      '--virtual-time-budget=600000', '--dump-dom', url],
                     capture_output=True, timeout=900).stdout.decode('utf-8', 'replace')
server.shutdown()

m = re.search(r'<pre id="out">(.*?)</pre>', out, re.S)
report = html.unescape(m.group(1)) if m else '(no report: the test page did not finish)'
title = re.search(r'<title>(.*?)</title>', out)
sys.stdout.reconfigure(encoding='utf-8')
print(report)
sys.exit(0 if title and title.group(1) == 'PASSED' else 1)
