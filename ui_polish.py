#!/usr/bin/env python3
from pathlib import Path
import re

PATH = Path("index.html")
PHONE_DISPLAY = "091.6511.609"
PHONE_TEL = "+84916511609"
FOOTER_DESC = (
    "Trang thực hành phục vụ công tác quy hoạch nông thôn tại xã Vĩnh Thịnh. "
    "Ưu tiên văn bản Trung ương đang hiệu lực, quy định của tỉnh Gia Lai và hồ sơ quy hoạch "
    "đã được phê duyệt tại địa phương áp dụng tỉnh Gia Lai."
)

CSS = r'''
/* VĨNH THỊNH — UI/UX POLISH + OFFICIAL CONTACT */
html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-behavior:smooth}
body{overflow-x:hidden}
.page-header-inner{
  display:flex!important;
  align-items:center!important;
  gap:18px!important;
  flex-wrap:nowrap!important;
}
.page-header-left{flex:1 1 auto!important;min-width:0!important}
.page-header-left h1{font-size:clamp(16px,1.55vw,24px)!important;line-height:1.28!important;text-wrap:balance}
.page-header-left p{max-width:850px;line-height:1.55!important}

/* Khối đầu mối chuyên môn: ưu tiên góc phải phía trên trên desktop */
.author-card{
  flex:0 0 auto!important;
  margin-left:auto!important;
  min-width:330px!important;
  max-width:390px!important;
  padding:12px 14px!important;
  gap:12px!important;
  align-items:center!important;
  border-radius:16px!important;
  border:1px solid rgba(201,154,24,.58)!important;
  border-top:3px solid var(--red)!important;
  background:linear-gradient(145deg,rgba(255,255,255,.96),rgba(255,249,226,.93))!important;
  box-shadow:0 12px 28px rgba(87,57,10,.12),0 2px 8px rgba(198,40,40,.06)!important;
  backdrop-filter:blur(14px);
  -webkit-backdrop-filter:blur(14px);
  position:relative!important;
  overflow:hidden!important;
}
.author-card::after{
  content:"";position:absolute;right:0;top:0;width:4px;height:100%;
  background:linear-gradient(180deg,var(--gold),var(--red));opacity:.9
}
.author-avatar{width:66px!important;height:66px!important;min-width:66px!important;flex:0 0 66px!important}
.author-avatar img{object-position:center 28%!important}
.author-info{display:flex!important;flex-direction:column!important;align-items:flex-start!important;min-width:0!important;gap:2px!important}
.author-eyebrow{
  display:block;font-size:8.5px;line-height:1.2;font-weight:900;letter-spacing:.9px;
  text-transform:uppercase;color:#8d2424;background:#fff0ee;border:1px solid rgba(198,40,40,.15);
  border-radius:999px;padding:3px 7px;margin-bottom:2px
}
.author-role{font-size:10.5px!important;font-weight:800!important;line-height:1.25!important}
.author-name{font-size:14px!important;font-weight:900!important;line-height:1.25!important;white-space:normal!important}
.author-sub{font-size:9.8px!important;line-height:1.35!important}
.author-phone{
  display:inline-flex;align-items:center;justify-content:center;gap:6px;
  min-height:34px;margin-top:5px;padding:6px 10px;border-radius:10px;
  color:#7a1218!important;text-decoration:none!important;font-size:11px;font-weight:900;letter-spacing:.15px;
  background:linear-gradient(180deg,#fff8df,#fff0b5);border:1px solid rgba(201,154,24,.6);
  box-shadow:0 3px 9px rgba(94,62,7,.07);transition:transform .15s ease,box-shadow .15s ease,border-color .15s ease
}
.author-phone:hover,.author-phone:focus-visible{transform:translateY(-1px);box-shadow:0 6px 14px rgba(94,62,7,.12);border-color:var(--red);outline:none}
.author-phone:focus-visible{box-shadow:0 0 0 3px rgba(198,40,40,.13),0 6px 14px rgba(94,62,7,.12)}

/* Footer: liên hệ rõ ràng, dễ bấm */
.brand-footer-contact{margin:5px 0 6px}
.brand-footer-phone{
  display:inline-flex;align-items:center;gap:7px;min-height:38px;padding:7px 12px;border-radius:10px;
  color:#8d2424!important;text-decoration:none!important;font-weight:900;font-size:12px;
  background:rgba(255,255,255,.72);border:1px solid rgba(201,154,24,.5)
}
.brand-footer-phone:hover,.brand-footer-phone:focus-visible{background:#fff8df;border-color:var(--red);outline:none}
.brand-footer-desc{max-width:900px!important;line-height:1.6!important}

/* Điều hướng và nội dung: tap target, scroll ngang an toàn trên màn hình nhỏ */
.tab-bar{overflow-x:auto!important;overscroll-behavior-inline:contain;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch;scrollbar-width:none}
.tab-bar::-webkit-scrollbar{display:none}
.tab-btn{min-height:44px!important;display:flex!important;align-items:center!important;justify-content:center!important;scroll-snap-align:start;white-space:nowrap}
.tab-content{overflow-wrap:anywhere}
table.data-table,table.legal-table{width:100%!important}
.qh-export-btn,.local-link{min-height:40px;align-items:center}
a,button{touch-action:manipulation}

@media(max-width:1080px){
  .page-header-inner{flex-wrap:wrap!important}
  .page-header-left{flex:1 1 calc(100% - 115px)!important}
  .author-card{width:100%!important;max-width:none!important;min-width:0!important;margin-left:0!important}
  .author-info{flex:1 1 auto!important}
  .author-phone{margin-left:auto}
}
@media(max-width:760px){
  .page-header-inner{gap:12px!important;padding:13px 14px!important}
  .header-logo{width:62px!important;height:62px!important;flex:0 0 62px!important}
  .page-header-left{flex:1 1 calc(100% - 80px)!important}
  .page-header-left h1{font-size:clamp(15px,4.3vw,20px)!important}
  .page-header-left p{font-size:10.5px!important;line-height:1.45!important}
  .author-card{padding:10px 11px!important;gap:10px!important}
  .author-avatar{width:58px!important;height:58px!important;min-width:58px!important;flex-basis:58px!important}
  .author-phone{min-height:40px;padding:7px 11px}
  .tab-content{padding-left:12px!important;padding-right:12px!important}
  table.data-table,table.legal-table{display:block!important;max-width:100%!important;overflow-x:auto!important;-webkit-overflow-scrolling:touch}
}
@media(max-width:520px){
  .page-header-inner{align-items:flex-start!important}
  .header-logo{width:54px!important;height:54px!important;flex-basis:54px!important;border-radius:12px!important}
  .page-header-left{flex:1 1 calc(100% - 68px)!important}
  .page-header-left p{display:none!important}
  .author-card{display:grid!important;grid-template-columns:54px minmax(0,1fr)!important;align-items:center!important}
  .author-avatar{width:54px!important;height:54px!important;min-width:54px!important;grid-row:1 / span 2}
  .author-info{width:100%!important}
  .author-eyebrow{font-size:7.8px}
  .author-name{font-size:13px!important}
  .author-phone{grid-column:1 / -1!important;width:100%!important;margin:6px 0 0!important;min-height:44px!important;font-size:12px}
  .tab-btn{min-width:max-content!important;padding-left:13px!important;padding-right:13px!important}
  .brand-footer-phone{width:100%;justify-content:center;min-height:44px}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.author-phone{transition:none}}
@media print{.author-phone,.brand-footer-phone{color:#111!important;background:#fff!important;box-shadow:none!important}}
'''


def main() -> None:
    html = PATH.read_text(encoding="utf-8")

    # Ensure mobile viewport is present for predictable responsive behavior.
    if 'name="viewport"' not in html:
        html = html.replace(
            "</head>",
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n</head>',
            1,
        )

    # Professional top-right contact block in the page header.
    author = f'''<div class="author-info">
          <span class="author-eyebrow">Đầu mối chuyên môn</span>
          <span class="author-role">Cán bộ xã · Phòng Kinh tế</span>
          <span class="author-name">Nguyễn Xuân Nương</span>
          <span class="author-sub">Xã Vĩnh Thịnh · tỉnh Gia Lai</span>
          <a class="author-phone" href="tel:{PHONE_TEL}" aria-label="Gọi số {PHONE_DISPLAY}">📞 {PHONE_DISPLAY}</a>
        </div>'''
    html, n = re.subn(r'<div class="author-info">.*?</div>', author, html, count=1, flags=re.S)
    if n != 1:
        raise RuntimeError(f"Could not replace author contact block: {n}")

    # Footer: requested phone number + shortened Gia Lai-only description.
    footer = (
        '<div class="brand-footer-name">Nguyễn Xuân Nương — Xã Vĩnh Thịnh, tỉnh Gia Lai</div>'
        f'<div class="brand-footer-contact"><a class="brand-footer-phone" href="tel:{PHONE_TEL}" '
        f'aria-label="Gọi số {PHONE_DISPLAY}">📞 {PHONE_DISPLAY}</a></div>'
        f'<p class="brand-footer-desc">{FOOTER_DESC}</p>'
    )
    html, n = re.subn(
        r'<div class="brand-footer-name">.*?</div>\s*(?:<div class="brand-footer-contact">.*?</div>\s*)?<p class="brand-footer-desc">.*?</p>',
        footer,
        html,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise RuntimeError(f"Could not replace footer contact block: {n}")

    if "</style>" not in html:
        raise RuntimeError("Missing </style> marker")
    html = html.replace("</style>", CSS + "\n</style>", 1)

    required = [PHONE_DISPLAY, f"tel:{PHONE_TEL}", FOOTER_DESC, "Đầu mối chuyên môn"]
    for marker in required:
        if marker not in html:
            raise RuntimeError(f"Missing UI marker: {marker}")

    PATH.write_text(html, encoding="utf-8")
    print("Applied responsive UI polish and Vinh Thinh contact information")


if __name__ == "__main__":
    main()
