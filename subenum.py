#!/usr/bin/env python3
"""
SubEnum — Subdomain enumerator + HTTP probe.
Usage:
    python3 subenum.py <domain> [--wordlist words.txt] [--timeout 10] [--output out.json]

Output:
    - JSON with alive subdomains, status code, title, tech hints
    - Saves to --output if provided
"""
import argparse, json, socket, sys
from urllib.parse import urlparse
import requests
from datetime import datetime, timezone, timedelta

DEFAULT_TIMEOUT = 10
DEFAULT_WORDLIST = "words.txt"

def now_wib():
    return datetime.now(timezone(timedelta(hours=7))).strftime('%Y-%m-%d %H:%M:%S WIB')

def load_wordlist(path):
    try:
        with open(path, 'r') as f:
            return [line.strip() for line in f if line.strip() and not line.startswith('#')]
    except FileNotFoundError:
        return []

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

def enumerate(domain, wordlist_path=None, timeout=DEFAULT_TIMEOUT):
    if wordlist_path is None:
        wordlist_path = DEFAULT_WORDLIST
    
    words = load_wordlist(wordlist_path)
    if not words:
        words = ['www', 'api', 'mail', 'admin', 'dev', 'test', 'staging', 'app', 'portal', 'blog']
    
    results = []
    for word in words:
        sub = f"{word}.{domain}"
        info = probe(sub, timeout)
        if info:
            results.append({
                'subdomain': sub,
                'status': info['status'],
                'title': info['title'],
                'tech': info['tech'],
                'url': info['url'],
            })
    
    return {
        'timestamp': now_wib(),
        'domain': domain,
        'total_tested': len(words),
        'alive_count': len(results),
        'results': results,
    }

def main():
    parser = argparse.ArgumentParser(description='Subdomain enumerator + HTTP probe')
    parser.add_argument('domain', help='Target domain (contoh: example.com)')
    parser.add_argument('--wordlist', help='Path ke wordlist', default=None)
    parser.add_argument('--timeout', type=int, default=DEFAULT_TIMEOUT)
    parser.add_argument('--output', help='Output JSON file', default=None)
    args = parser.parse_args()

    report = enumerate(args.domain, args.wordlist, args.timeout)
    
    print(json.dumps(report, indent=2))
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"\n[+] Report saved to {args.output}")

if __name__ == '__main__':
    main()
