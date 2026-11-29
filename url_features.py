import re
from urllib.parse import urlparse

FEATURES = ["having_IP_Address", "URL_Length", "Shortining_Service",
            "having_At_Symbol", "double_slash_redirecting", "Prefix_Suffix",
            "having_Sub_Domain", "SSLfinal_State", "HTTPS_token"]

SHORTENERS = ["bit.ly", "goo.gl", "tinyurl.com", "t.co", "ow.ly", "is.gd",
              "buff.ly", "adf.ly", "cutt.ly", "rb.gy", "shorturl.at", "tiny.cc"]

def extract(url):
    """Turn a URL into the 9 feature values (-1 phishing, 0 suspicious, 1 legit)."""
    url = url.strip()
    if not re.match(r"^[a-zA-Z]+://", url):
        url = "http://" + url
    p = urlparse(url)
    host = (p.hostname or "").lower()

    ip = -1 if re.fullmatch(r"(\d{1,3}\.){3}\d{1,3}", host) or host.startswith("0x") else 1
    n = len(url)
    length = 1 if n < 54 else (0 if n <= 75 else -1)
    short = -1 if any(host == s or host.endswith("." + s) for s in SHORTENERS) else 1
    at = -1 if "@" in url else 1
    dslash = -1 if url.rfind("//") > 7 else 1
    prefix = -1 if "-" in host else 1
    h = host[4:] if host.startswith("www.") else host
    dots = h.count(".")
    sub = 1 if dots <= 1 else (0 if dots == 2 else -1)
    ssl = 1 if p.scheme == "https" else -1
    token = -1 if "https" in host else 1
    return [ip, length, short, at, dslash, prefix, sub, ssl, token]
