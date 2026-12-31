
import urllib.request
import re

SOURCE = "https://raw.githubusercontent.com/iplocate/free-proxy-list/main/countries/AU/proxies.txt"

data = urllib.request.urlopen(SOURCE, timeout=30).read().decode()

proxies = []

for line in data.splitlines():
    line = line.strip()

    if line.startswith("socks5://"):
        line = "socks://" + line[9:]

    if line.startswith("socks://"):
        if re.fullmatch(r"socks://[a-zA-Z0-9.:-]+", line):
            proxies.append(line)

with open("subscription.txt", "w") as f:
    f.write("\n".join(dict.fromkeys(proxies)))

print(f"Converted {len(proxies)} proxies")
