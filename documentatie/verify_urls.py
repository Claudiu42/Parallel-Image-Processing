import re
import urllib.request
import urllib.error
import ssl

with open('/home/claudiu/Licenta/documentatie/Documentatie_latex/referinte.bib', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract URLs
urls = set(re.findall(r'url=\{(.*?)\}', content))
howpub_urls = set(re.findall(r'howpublished=\{\\url\{(.*?)\}\}', content))
direct_urls = set(re.findall(r'https?://[^\s\}\,]+', content))

all_urls = urls.union(howpub_urls).union(direct_urls)
# Filter out some garbage
all_urls = {u for u in all_urls if u.startswith('http') and not u.endswith('.pdf')}

print(f"Found {len(all_urls)} URLs to check.")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

failed = []
success = 0

for i, url in enumerate(all_urls):
    url = url.strip(',').strip('}')
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        urllib.request.urlopen(req, context=ctx, timeout=5)
        success += 1
    except urllib.error.HTTPError as e:
        if e.code in [403, 401]: # Sometimes academic sites block scrapers, consider it valid but protected
            success += 1
        else:
            failed.append((url, e.code))
    except Exception as e:
        failed.append((url, str(e)))

print(f"Successfully checked {success} URLs (Working or Protected).")
if failed:
    print("Failed URLs:")
    for url, err in failed:
        print(f"- {url}: {err}")
else:
    print("All URLs are reachable!")
