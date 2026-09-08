#!/usr/bin/env python3
"""
SubEnum — Subdomain enumerator + HTTP probe.
By Gopyr
"""
import argparse, json, sys, os
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
import requests
from datetime import datetime, timezone, timedelta

DEFAULT_TIMEOUT = 5
DEFAULT_WORDS = ['www', 'api', 'mail', 'admin', 'dev', 'test', 'staging', 'app', 'portal', 'blog', 'dashboard', 'auth']

LOGO = """
 _______       _______                 
|     .?|.--.--|    ___|.--.--..---.-.
|   --._||  |  |    ___||  |  ||  _  |
|_____|  |___  |___|    |___  ||___._|
         |_____|         |_____|       
By Gopyr
"""

def now_wib():
    return datetime.now(timezone(timedelta(hours=7))).strftime('%Y-%m-%d %H:%M:%S WIB')

def probe(subdomain, timeout=DEFAULT_TIMEOUT):
    urls = [f"https://{subdomain}", f"http://{subdomain}"]
    for url in urls:
        try:
            r = requests.get(url, timeout=timeout, allow_redirects=True, verify=False)
            return {
                'url': url,
                'status': r.status_code,
                'title': extract_title(r.text),
                'tech': guess_tech(r.headers),
            }
        except Exception:
            continue
    return None

def extract_title(html):
    try:
        start = html.find('<title>') + 7
        end = html.find('</title>', start)
        if start > 6 and end > start:
            return html[start:end].strip()[:80]
    except Exception:
        pass
    return ''

def guess_tech(headers):
    h = {k.lower(): v.lower() for k, v in headers.items()}
    tech = []
    if 'server' in h:
        tech.append(h['server'])
    if 'x-powered-by' in h:
        tech.append(h['x-powered-by'])
    if 'cf-ray' in h:
        tech.append('cloudflare')
    return ', '.join(tech) if tech else 'unknown'

def enumerate_domain(domain, words, timeout):
    results = []
    print(f"\n[+] Memulai enumerasi untuk: {domain} ({len(words)} wordlist)")
    for word in words:
        sub = f"{word}.{domain}"
        info = probe(sub, timeout)
        if info:
            print(f"  [ALIVE] {info['url']} [{info['status']}] - {info['title']} ({info['tech']})")
            results.append({
                'subdomain': sub,
                'status': info['status'],
                'title': info['title'],
                'tech': info['tech'],
                'url': info['url'],
            })
        else:
            print(f"  [DEAD]  {sub}")
    
    return {
        'timestamp': now_wib(),
        'domain': domain,
        'total_tested': len(words),
        'alive_count': len(results),
        'results': results,
    }

def interactive_menu():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(LOGO)
    print("SubEnum Interactive Mode\n")
    domain = input("Masukkan Domain Target (contoh: example.com): ").strip()
    if not domain:
        print("Domain tidak boleh kosong.")
        sys.exit(1)
    
    out = input("Simpan output JSON (default: result.json): ").strip() or "result.json"
    
    report = enumerate_domain(domain, DEFAULT_WORDS, DEFAULT_TIMEOUT)
    with open(out, 'w') as f:
        json.dump(report, f, indent=2)
    print(f"\n[+] Selesai! Ditemukan {report['alive_count']} subdomain aktif.")
    print(f"[+] Laporan disimpan ke {out}")

def main():
    if len(sys.argv) == 1:
        interactive_menu()
        return

    parser = argparse.ArgumentParser(description='SubEnum — Subdomain enumerator + HTTP probe By Gopyr')
    parser.add_argument('domain', nargs='?', help='Target domain')
    parser.add_argument('--wordlist', help='Path ke wordlist', default=None)
    parser.add_argument('--timeout', type=int, default=DEFAULT_TIMEOUT)
    parser.add_argument('--output', help='Output JSON file', default='result.json')
    args = parser.parse_args()

    if not args.domain:
        interactive_menu()
        return

    words = DEFAULT_WORDS
    if args.wordlist:
        try:
            with open(args.wordlist, 'r') as wf:
                words = [l.strip() for l in wf if l.strip() and not l.startswith('#')]
        except Exception as e:
            print(f"[-] Gagal membaca wordlist: {e}")

    report = enumerate_domain(args.domain, words, args.timeout)
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"\n[+] Report saved to {args.output}")

if __name__ == '__main__':
    main()
