#!/usr/bin/env python3
"""Build the NXH static page without changing its informational content.

The source snapshot supplied for this project identifies
https://quytrinh-quyhoachcapxa.netlify.app/ as its origin. This builder downloads
that page, changes only presentation assets/styles, and writes index.html.
"""

from pathlib import Path
import re
import urllib.request

SOURCE_URL = "https://quytrinh-quyhoachcapxa.netlify.app/"
OUT = Path("index.html")

THEME = r"""
/* NXH THEME 2026 — presentation only; informational content is unchanged */
:root{
  --navy:#17120d;--blue:#b8860b;--lblue:#fff8df;--teal:#8f6f19;--lteal:#fff9e8;
  --gold:#c99a18;--lgold:#fff7d8;--red:#c62828;--lred:#fff0ee;--green:#846d20;
  --lgreen:#fff9df;--orange:#b85f14;--lorng:#fff3e5;--purple:#8e4a3d;
  --lpurple:#fff0ec;--slate:#5f554b;--lslate:#f7f2e8;--maroon:#8d2424;
  --lmaroon:#fff0ee;--indigo:#7f5e17;--lindigo:#fff5d9;--lgray:#faf7ef;
  --white:#fff;--ink:#151515;--line:#e8d9ad;
}
html{background:#fff}
body{
  color:var(--ink)!important;background-color:#fff!important;
  background-image:
    linear-gradient(45deg,rgba(201,154,24,.055) 25%,transparent 25%,transparent 75%,rgba(198,40,40,.035) 75%),
    linear-gradient(45deg,rgba(198,40,40,.028) 25%,transparent 25%,transparent 75%,rgba(201,154,24,.045) 75%)!important;
  background-position:0 0,16px 16px!important;background-size:32px 32px!important;
}
.wrap{background:rgba(255,255,255,.96)!important;border-left:1px solid rgba(201,154,24,.24);border-right:1px solid rgba(198,40,40,.15);box-shadow:0 18px 55px rgba(74,50,8,.10)!important}
.page-header{
  color:#151515!important;
  background:radial-gradient(circle at 88% 18%,rgba(198,40,40,.10),transparent 28%),radial-gradient(circle at 8% 20%,rgba(245,194,66,.20),transparent 31%),linear-gradient(120deg,#fff,#fff9e0)!important;
  border-bottom:1px solid rgba(201,154,24,.34);box-shadow:0 6px 18px rgba(71,48,8,.08)!important;
}
.page-header h1{color:#111!important}.page-header p{color:#4a433a!important;opacity:1!important}
.header-logo{width:84px!important;height:84px!important;background:#fffdf7!important;border:2px solid var(--gold);border-radius:18px!important;box-shadow:0 7px 22px rgba(201,154,24,.19),0 0 0 5px rgba(198,40,40,.045)!important}
.header-logo img{width:100%!important;height:100%!important;object-fit:contain!important;transform:scale(.94)!important}
.author-card{color:#171717!important;background:rgba(255,255,255,.84)!important;border:1px solid rgba(201,154,24,.52)!important;box-shadow:0 6px 20px rgba(80,55,11,.08)!important}
.author-avatar{border-color:var(--red)!important;box-shadow:0 0 0 3px rgba(201,154,24,.26),0 4px 13px rgba(90,45,18,.15)!important}
.author-role{color:var(--red)!important}.author-name{color:#111!important}.author-sub{color:#4a433a!important}
.header-gold-bar{height:4px!important;background:linear-gradient(90deg,#f3ca55,#d29d19,#f3ca55)!important}
.header-rainbow-bar{height:3px!important;background:linear-gradient(90deg,#f1c84f 0 36%,#c62828 36% 43%,#f5d66d 43% 76%,#a91f1f 76% 82%,#f0c748 82% 100%)!important}
.tab-bar{background:rgba(255,253,247,.97)!important;border-bottom:1px solid var(--line);box-shadow:0 4px 14px rgba(70,48,10,.07)!important;backdrop-filter:blur(10px)}
.tab-btn{color:#1b1b1b!important;border-top-color:rgba(201,154,24,.45)!important;background:transparent!important}
.tab-btn:hover{color:#111!important;filter:none!important;background:linear-gradient(180deg,#fff9e8,#fff0d9)!important}
.tab-btn[data-tab].active{color:#111!important;background:linear-gradient(180deg,#ffe9a3,#fff7d8)!important;border-top-color:var(--gold)!important;border-bottom-color:var(--red)!important;box-shadow:inset 0 -1px 0 var(--red)}
.tab-content{background:rgba(255,255,255,.73)!important}
h1,h2,h3,h4,h5,h6,h2.sec-title,.step-title,.cl-name,.form-doc .fd-title,.form-doc h4,.form-doc .md-render h1,.form-doc .md-render h2,.form-doc .md-render h3,.form-doc .md-render h4{color:#171717!important}
h2.sec-title{border-bottom-color:var(--gold)!important}.roman{color:#111!important;background:#fff0b0!important;border:1px solid var(--gold)!important}
p.lead,ul.plain,.step-detail,.qh-field-row label{color:#2d2b28!important}
.part-banner,.part-banner.a{color:#181818!important;background:linear-gradient(90deg,#fff1ba,#fff9e6)!important;border-left:4px solid var(--red)!important;border-top:1px solid rgba(201,154,24,.22);border-bottom:1px solid rgba(201,154,24,.22)}
.flow-phase-title,.cl-section-header{color:#171717!important;background:linear-gradient(90deg,#ffe49a,#fff4cd)!important;border-left:4px solid var(--red)!important}
.flow-steps{background:#fffdfa!important;border-color:var(--line)!important}.flow-step{border-color:#eee2c7!important}.flow-step::after{color:var(--red)!important}
.step-num{color:#111!important;background:#f5cc55!important;border:1px solid #d5a21c}.step-time{color:#755d13!important}.step-org{color:#8f2020!important}
table.legal-table,table.data-table{background:#fff!important;border:1px solid #eadfca;box-shadow:0 5px 18px rgba(77,50,7,.035)}
table.legal-table th,table.data-table th{color:#171717!important;background:linear-gradient(180deg,#ffe8a0,#f8d66d)!important;border-bottom:2px solid var(--red)}
table.legal-table td,table.data-table td{color:#252525!important;border-bottom-color:#eee4d0!important}table.legal-table tr:nth-child(even) td,table.data-table tr:nth-child(even) td{background:#fffdf8!important}table.legal-table tr:hover td,table.data-table tr:hover td{background:#fff7dd!important}.law-ref{color:#9a2222!important}
.alert{color:#232323!important;border:1px solid rgba(201,154,24,.20)!important}.alert.warn{background:#fff6d5!important;border-left-color:var(--gold)!important}.alert.info{background:#fff9e8!important;border-left-color:#c99a18!important}.alert.danger{background:#fff0ee!important;border-left-color:var(--red)!important}.alert.succ{background:#fff8df!important;border-left-color:#a98822!important}
.cond-card{color:#222!important;background:#fffdf8!important;border:1px solid #eee1c3!important;border-left-width:4px!important}.cond-card.red,.cond-card.orange,.cond-card.purple,.cond-card.slate{background:linear-gradient(135deg,#fff3ef,#fffdf9)!important;border-left-color:var(--red)!important}.cond-card.blue,.cond-card.teal,.cond-card.gold,.cond-card.green{background:linear-gradient(135deg,#fff7d8,#fffdf8)!important;border-left-color:var(--gold)!important}.cond-title,.cond-title.red,.cond-title.blue,.cond-title.teal,.cond-title.gold,.cond-title.orange,.cond-title.green,.cond-title.purple,.cond-title.slate{color:#171717!important}
.auth-box{color:#222!important;background:#fffdf8!important}.auth-box.primary{border-color:var(--gold)!important}.auth-box.secondary{border-color:var(--red)!important}
.cl-section{background:#fff!important;border:1px solid #eee1c4;box-shadow:0 5px 18px rgba(69,45,8,.055)!important}.cl-section-header{border-bottom:2px solid var(--red)!important}.cl-item,.cl-cell{border-color:#eee3cd!important}.cl-cell{color:#252525!important}.cl-num,.cl-ref{color:#761d1d!important;background:#fffaf0!important}
.form-doc{color:#222!important;background:#fff!important;border:1px solid #e8dcc2!important;box-shadow:0 7px 22px rgba(75,51,10,.06)!important}.form-doc .fd-sub{color:#514b43!important}.form-doc .fd-fill,.form-doc .md-render em{color:#8f2020!important}.form-doc .fd-note{color:#6a6259!important;border-top-color:#dbcda9!important}
.qh-form-group-title{color:#171717!important;background:linear-gradient(90deg,#f3c94f,#ffe9a9)!important;border-left:3px solid var(--red)}.qh-field-row{border-bottom-color:#eee3cf!important}.qh-field-input{color:#171717!important;background:#fffdf8!important;border-color:#ddcfac!important}.qh-field-input:focus{border-color:var(--red)!important;background:#fff!important;box-shadow:0 0 0 3px rgba(198,40,40,.08)!important}
.badge-red,.badge-blue,.badge-gray,.mand-tag{color:#222!important}.badge-red,.mand-tag{background:#ffe7e2!important}.badge-blue{background:#fff0b9!important}.badge-gray{background:#f4efe3!important}
.qh-export-btn{color:#151515!important;background:linear-gradient(180deg,#f8d664,#e8bd3b)!important;border:1px solid #c99a18!important}.qh-export-btn:hover{color:#111!important;background:linear-gradient(180deg,#ffe18a,#f2c74e)!important}.qh-export-btn.saved{color:#111!important;background:linear-gradient(180deg,#ffd4ca,#ffb9ae)!important;border-color:var(--red)!important}
.hier-diagram-img{border:1px solid #eadcb9;border-radius:10px;background-color:#fffdf8!important;box-shadow:0 8px 24px rgba(76,50,8,.06)}
.brand-footer{color:#171717!important;background:radial-gradient(circle at 15% 50%,rgba(245,194,66,.18),transparent 26%),radial-gradient(circle at 85% 40%,rgba(198,40,40,.08),transparent 28%),linear-gradient(120deg,#fffdf7,#fff6dd)!important;border-top:3px solid var(--gold)!important;border-bottom:5px solid var(--red)}
.brand-footer-logo{width:68px!important;height:68px!important;border:2px solid var(--gold)!important;border-radius:16px!important;background:#fff!important;box-shadow:0 0 0 3px rgba(198,40,40,.06),0 5px 15px rgba(76,49,7,.11)!important}.brand-footer-logo img{object-fit:contain!important}.brand-footer-label{color:#a11f1f!important}.brand-footer-name{color:#171717!important}.brand-footer-desc{color:#50493f!important}
*{scrollbar-color:#d6aa2d #fff8e5}::selection{color:#111;background:#ffe48f}
@media(max-width:700px){.page-header-inner{padding:14px 15px!important}.header-logo{width:70px!important;height:70px!important;border-radius:14px!important}.author-card{width:100%;justify-content:center}.tab-btn{min-width:118px!important}.tab-content{padding-left:14px!important;padding-right:14px!important}}
@media print{body{background:#fff!important}.page-header,.brand-footer{background:#fff8df!important}}
"""


def fetch_source() -> str:
    req = urllib.request.Request(
        SOURCE_URL,
        headers={"User-Agent": "Mozilla/5.0 NXH-GitHub-Pages-Builder/1.0"},
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = resp.read()
    return data.decode("utf-8", errors="strict")


def build(src: str) -> str:
    original = src

    # Replace only the two logo image sources. No text/content nodes are edited.
    src, n1 = re.subn(
        r'(<div class="header-logo">\s*<img\s+src=")[^"]+("[^>]*>)',
        r'\1assets/logo.svg\2',
        src,
        count=1,
        flags=re.S,
    )
    src, n2 = re.subn(
        r'(<div class="brand-footer-logo">\s*<img\s+src=")[^"]+("[^>]*>)',
        r'\1assets/logo.svg\2',
        src,
        count=1,
        flags=re.S,
    )
    if n1 != 1 or n2 != 1:
        raise RuntimeError(f"Expected one header logo and one footer logo; got {n1=} {n2=}")

    if "</style>" not in src:
        raise RuntimeError("No </style> marker found in source")
    src = src.replace("</style>", THEME + "\n</style>", 1)

    # Add favicon only; title and all page information remain as supplied.
    if "</head>" in src:
        src = src.replace("</head>", '<link rel="icon" href="assets/logo.svg" type="image/svg+xml">\n</head>', 1)

    # Guardrail: key informational title must remain present.
    key = "Quy trình lập, thẩm định, phê duyệt Quy hoạch đô thị và nông thôn"
    if key not in original or key not in src:
        raise RuntimeError("Source title changed unexpectedly")
    return src


def main() -> None:
    src = fetch_source()
    result = build(src)
    OUT.write_text(result, encoding="utf-8")
    Path(".nojekyll").write_text("", encoding="utf-8")
    print(f"Built {OUT} ({OUT.stat().st_size:,} bytes) from {SOURCE_URL}")


if __name__ == "__main__":
    main()
