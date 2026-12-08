#!/usr/bin/env python3
"""Check the built portfolio routes and assets using only the Python standard library."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json,re,sys

root=Path(sys.argv[1] if len(sys.argv)>1 else "_site")
source="--source" in sys.argv[2:]
routes={"/":"_pages/about.html","/research/":"_pages/research.html","/talks/":"_pages/talks.html"} if source else {"/":"index.html","/research/":"research/index.html","/talks/":"talks/index.html"}
class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.urls=[];self.headings=[];self.stack=None;self.canonical=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        for key in ("href","src"):
            if key in a:self.urls.append(a[key])
        if re.fullmatch("h[1-6]",tag):self.stack=[tag,""]
        if tag=="link" and a.get("rel")=="canonical":self.canonical=a.get("href")
    def handle_data(self,data):
        if self.stack:self.stack[1]+=data
    def handle_endtag(self,tag):
        if self.stack and tag==self.stack[0]:self.headings.append(tuple(self.stack));self.stack=None
pages={}
for route,relative in routes.items():
    p=root/relative
    assert p.is_file(),f"Missing route: {route}"
    text=p.read_text(encoding="utf-8-sig")
    if source:text=text.split("---",2)[2].lstrip()
    page=Page();page.feed(text);pages[route]=(text,page)
    assert sum(tag=="h1" for tag,title in page.headings)==1,f"Invalid H1 count: {route}"
    assert not any(re.search(r"[.\u3002\uff0e]$",title.strip()) for tag,title in page.headings),f"Heading punctuation: {route}"
    assert 'noindex' not in text.lower(),f"Preview robots directive: {route}"
    assert '127.0.0.1' not in text and 'localhost' not in text,f"Preview URL: {route}"
    assert page.canonical=="https://yrxu.github.io"+route,f"Canonical URL: {route}"
    assert 'href="/talks/"' in text,f"Internal Talks navigation: {route}"
    for url in page.urls:
        parsed=urlsplit(url)
        if parsed.scheme or not parsed.path.startswith("/"):continue
        local=unquote(parsed.path)
        if local in routes:target=root/routes[local]
        else:
            target=root/local.lstrip("/")
            if local.endswith("/"):target=target/"index.html"
        assert target.is_file(),f"Broken local asset/link in {route}: {url}"
home=pages["/"][0];research=pages["/research/"][0];talks=pages["/talks/"][0]
assert 'datetime="2026-12-08"' in home,"Inflow publication date"
assert 'https://www.aanda.org/articles/aa/full_html/2026/12/aa63387-26/aa63387-26.html' in home,"Published inflow paper"
assert 'PUBLISHED · A&A LETTERS' in home and 'Read the paper' in home,"Published News wording"
astro="https://astrobites.org/2026/07/30/ufo-sighting-in-a-dead-galaxy/"
assert astro in home and astro in research,"Astrobites coverage"
assert 'd41586-025-01421-4' in research and 'psaf070' in research,"PDS 456 companion sources"
for name in ["inflow-fig3.png","pds456-fig2.png","pds456-pasj-fig2.png","quiescent-fig5.png","xray-lags-fig2.png","wind-response-fig8.png","soft-excess-fig6.png"]:
    assert name in research,f"Missing selected figure: {name}"
ids=re.findall(r'<article class="study[^"]*" id="([^"]+)"',research)
assert ids==["inflow","quiescent","pds456","xray-lags","wind-response","soft-excess"],"Research order"
assert '6 selected projects' in research,"Research count"
assert all(f'id="{removed}"' not in research for removed in ["mrk1044","1h1934","1h0707","gs1354"]),"Unselected research entries"
assert 'If confirmed' in research and 'A relativistic inflow candidate' in research,"Inflow candidate status"
assert 'November 24, 2026' in research,"Inflow acceptance date"
for route,(text,page) in pages.items():
    assert '<meta name="color-scheme" content="dark">' in text,f"Dark color scheme: {route}"
    assert '<meta name="theme-color" content="#0b0d10">' in text,f"Dark theme metadata: {route}"
assert '--paper:#0b0d10' in (root/"styles.css").read_text(encoding="utf-8"),"Dark background palette"
metadata=json.loads((root/"assets/sources.json").read_text(encoding="utf-8"))
assert [s["id"] for s in metadata]==ids,"Research metadata matches displayed selection"
assert metadata[0]["figure"]=="inflow-fig3.png" and metadata[0]["fig"]==3,"Inflow comparison figure"
dates=re.findall(r'<article class="talk-entry" data-date="([^"]+)"',talks)
assert dates==["2025-11-14","2025-09-09","2023-05-23"],"Talk order"
assert "LUBcw0kSaVw" in talks and "BV1fHpxzCEJC" in talks and "CoN8B2LujHQ" in talks,"Talk recordings"
assert (root/"assets/Yerong_XU_CV.pdf").read_bytes().startswith(b"%PDF-"),"CV PDF"
print("Portfolio validation passed: three routes, local assets, seven figures, dark theme, sources, dates, ordering, and headings.")
