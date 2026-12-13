#!/usr/bin/env python3
"""
SEO Audit Checker - proste narzędzie do audytu on-page SEO.
Autor: StronyzAI.pl | Kamil Dębicki (https://stronyzai.pl)
Licencja: MIT
"""

import sys
import re
import urllib.request
from html.parser import HTMLParser

class SeoMetaParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.meta_description = ""
        self.canonical = ""
        self.robots = ""
        self.h1_tags = []
        self.has_json_ld = False
        self.open_graph = {}
        
        self._in_title = False
        self._in_h1 = False
        self._current_h1 = ""
        self._in_script = False
        self._script_type = ""

    def handle_starttag(self, tag, attrs):
        attr_dict = {k.lower(): v for k, v in attrs if v is not None}
        tag_lower = tag.lower()

        if tag_lower == "title":
            self._in_title = True
        elif tag_lower == "h1":
            self._in_h1 = True
            self._current_h1 = ""
        elif tag_lower == "script":
            self._in_script = True
            self._script_type = attr_dict.get("type", "").lower()
            if "application/ld+json" in self._script_type:
                self.has_json_ld = True
        elif tag_lower == "meta":
            name = attr_dict.get("name", "").lower()
            prop = attr_dict.get("property", "").lower()
            content = attr_dict.get("content", "")
            
            if name == "description":
                self.meta_description = content
            elif name == "robots":
                self.robots = content
            elif prop.startswith("og:"):
                self.open_graph[prop] = content
        elif tag_lower == "link":
            rel = attr_dict.get("rel", "").lower()
            if "canonical" in rel:
                self.canonical = attr_dict.get("href", "")

    def handle_endtag(self, tag):
        tag_lower = tag.lower()
        if tag_lower == "title":
            self._in_title = False
        elif tag_lower == "h1":
            self._in_h1 = False
            if self._current_h1.strip():
                self.h1_tags.append(self._current_h1.strip())
        elif tag_lower == "script":
            self._in_script = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif self._in_h1:
            self._current_h1 += data

def audit_url(url: str):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    print(f"\n[+] Analizuję: {url}")
    print("=" * 60)

    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; SeoAuditChecker/1.0; +https://stronyzai.pl)"}
    )

    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            status = response.getcode()
            charset = response.headers.get_content_charset() or "utf-8"
            html_content = response.read().decode(charset, errors="replace")
    except Exception as e:
        print(f"[-] Błąd pobierania strony: {e}")
        return

    print(f"HTTP Status: {status} OK\n")

    parser = SeoMetaParser()
    parser.feed(html_content)

    title = parser.title.strip()
    title_len = len(title)
    print(f"1. Title ({title_len} zn.):")
    if 30 <= title_len <= 65:
        print(f"   [OK] \"{title}\"")
    else:
        print(f"   [UWAGA] \"{title}\" (zalecane: 30-65 znaków)")

    desc = parser.meta_description.strip()
    desc_len = len(desc)
    print(f"\n2. Meta Description ({desc_len} zn.):")
    if 100 <= desc_len <= 165:
        print(f"   [OK] \"{desc}\"")
    elif desc_len == 0:
        print("   [BRAK] Brak meta description!")
    else:
        print(f"   [UWAGA] \"{desc}\" (zalecane: 100-165 znaków)")

    print("\n3. Tag Canonical:")
    if parser.canonical:
        print(f"   [OK] {parser.canonical}")
    else:
        print("   [UWAGA] Brak tagu canonical.")

    print(f"\n4. Nagłówki H1 (znaleziono: {len(parser.h1_tags)}):")
    if len(parser.h1_tags) == 1:
        print(f"   [OK] \"{parser.h1_tags[0]}\"")
    elif len(parser.h1_tags) == 0:
        print("   [BŁĄD] Brak nagłówka H1 na stronie!")
    else:
        print(f"   [UWAGA] Więcej niż jeden nagłówek H1:")
        for idx, h1 in enumerate(parser.h1_tags, 1):
            print(f"       {idx}. \"{h1}\"")

    print("\n5. Dane strukturalne (Schema.org / JSON-LD):")
    if parser.has_json_ld:
        print("   [OK] Wykryto skrypt application/ld+json.")
    else:
        print("   [INFO] Brak danych strukturalnych JSON-LD w kodzie.")

    print("\n6. Open Graph (podgląd w social media):")
    if parser.open_graph:
        for k, v in list(parser.open_graph.items())[:3]:
            print(f"   [OK] {k}: {v}")
    else:
        print("   [INFO] Brak podstawowych tagów og:*.")

    print("\n" + "=" * 60)
    print("Audyt zakończony. Narzędzie dostarczone przez StronyzAI.pl")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://stronyzai.pl"
    audit_url(target)
