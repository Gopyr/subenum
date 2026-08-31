# SubEnum
Subdomain enumerator + HTTP probe.

## Tujuan
- Enumerasi subdomain dari wordlist kecil
- Probe HTTP/HTTPS untuk hasil yang hidup
- Kumpulkan status code, title, dan tech hint

## Cara pakai
```bash
python3 subenum.py <domain> [--wordlist words.txt] [--timeout 10] [--output out.json]
```

## Parameter
- `domain` — domain target, misal `example.com`
- `--wordlist` — path wordlist (opsional)
- `--timeout` — timeout request dalam detik (default: 10)
- `--output` — file JSON output

## Preview output
```json
{
  "timestamp": "2026-08-31 14:33:37 WIB",
  "domain": "example.com",
  "total_tested": 10,
  "alive_count": 1,
  "results": [
    {
      "subdomain": "www.example.com",
      "status": 200,
      "title": "Example Domain",
      "tech": "cloudflare, cloudflare",
      "url": "https://www.example.com"
    }
  ]
}
```
