#!/usr/bin/env python3
from pathlib import Path
import re

PATH = Path("index.html")

def replace_tab(html: str, tab_id: str, inner: str, active: bool=False) -> str:
    cls = "tab-content active" if active else "tab-content"
    replacement = f'<div id="{tab_id}" class="{cls}">{inner}</div>'
    pattern = rf'<div id="{re.escape(tab_id)}" class="tab-content(?: active)?">.*?(?=<div id="tab\d+" class="tab-content(?: active)?"|<div class="brand-footer")'
    html, n = re.subn(pattern, replacement, html, count=1, flags=re.S)
    if n != 1:
        raise RuntimeError(f"Could not replace {tab_id}: {n}")
    return html

def remove_tab(html: str, tab_id: str) -> str:
    pattern = rf'<div id="{re.escape(tab_id)}" class="tab-content(?: active)?">.*?(?=<div id="tab\d+" class="tab-content(?: active)?"|<div class="brand-footer")'
    html, n = re.subn(pattern, "", html, count=1, flags=re.S)
    if n != 1:
        raise RuntimeError(f"Could not remove {tab_id}: {n}")
    return html

def flow(steps, title="QUY TRÌNH"):
    items = []
    for i, (name, org, detail, tm) in enumerate(steps, 1):
        items.append(
            f'<div class="flow-step"><div class="step-num">{i}</div>'
            f'<div class="step-title">{name}</div>'
            f'<div class="step-org">{org}</div>'
            f'<div class="step-detail">{detail}</div>'
            f'<div class="step-time">{tm}</div></div>'
        )
    return (
        '<div class="flow-phase">'
        f'<div class="flow-phase-title">📌 {title}</div>'
        f'<div class="flow-steps">{"".join(items)}</div></div>'
    )

TAB0 = r'''
<div class="part-banner a">🌾 CẨM NANG THỰC HÀNH QUY HOẠCH NÔNG THÔN — XÃ VĨNH THỊNH · TỈNH GIA LAI</div>
<div class="local-status-grid">
  <div class="local-status-card">
    <div class="local-kicker">QUY HOẠCH HIỆN HÀNH</div>
    <div class="local-big">Quy hoạch chung xã Vĩnh Thịnh đến năm 2045</div>
    <p>Được phê duyệt tại <strong>Quyết định số 748/QĐ-UBND ngày 12/11/2025 của UBND xã Vĩnh Thịnh</strong>.</p>
    <a class="local-link" href="https://vinhthinh.gialai.gov.vn/doanh-nghiep/thong-tin-quy-hoach" target="_blank" rel="noopener">↗ Trang thông tin quy hoạch chính thức của xã</a>
  </div>
  <div class="local-status-card redline">
    <div class="local-kicker">ĐỒ ÁN 1/500 ĐÃ CÔNG BỐ</div>
    <ul class="plain">
      <li>Khu thể dục thể thao xã Vĩnh Thịnh.</li>
      <li>Nhà văn hóa thôn Vĩnh Định, xã Vĩnh Thịnh.</li>
    </ul>
    <p class="local-small">Website ưu tiên tra cứu, quản lý và triển khai các hồ sơ quy hoạch nông thôn gắn trực tiếp với địa bàn xã.</p>
  </div>
</div>

<h2 class="sec-title"><span class="roman">1</span>Phạm vi website — chỉ giữ nội dung cần cho cấp xã</h2>
<div class="cond-grid">
  <div class="cond-card gold"><div class="cond-title gold">✅ Giữ lại</div><ul class="cond-list">
    <li>Quy hoạch chung xã: quản lý thực hiện, rà soát, điều chỉnh tổng thể khi cần.</li>
    <li>Điều chỉnh cục bộ quy hoạch do cấp xã tổ chức lập trên địa bàn Gia Lai.</li>
    <li>Quy hoạch chi tiết khu vực xây dựng và điều chỉnh cục bộ QHCT.</li>
    <li>Quy hoạch tổng mặt bằng cho dự án đủ điều kiện.</li>
    <li>Checklist hồ sơ, lấy ý kiến, thẩm định, phê duyệt, công bố, dữ liệu số và cắm mốc.</li>
  </ul></div>
  <div class="cond-card red"><div class="cond-title red">✂️ Đã lược bỏ khỏi menu chính</div><ul class="cond-list">
    <li>Quy hoạch phân khu đô thị và nội dung thuần đô thị.</li>
    <li>Thiết kế đô thị riêng — không phải trọng tâm vận hành thường xuyên của xã nông thôn.</li>
    <li>Cơ chế đặc thù chỉ áp dụng cho TP.HCM.</li>
  </ul></div>
</div>

<h2 class="sec-title"><span class="roman">2</span>Căn cứ pháp lý ưu tiên khi làm việc tại Vĩnh Thịnh</h2>
<table class="data-table"><thead><tr><th>Nhóm</th><th>Văn bản / hồ sơ cần kiểm tra</th><th>Dùng để làm gì</th></tr></thead><tbody>
<tr><td><strong>Luật</strong></td><td>Luật Quy hoạch đô thị và nông thôn số 47/2024/QH15; Luật số 144/2025/QH15 sửa đổi, bổ sung</td><td>Khung pháp lý về loại quy hoạch, thẩm quyền, lập — thẩm định — phê duyệt — điều chỉnh.</td></tr>
<tr><td><strong>Nghị định</strong></td><td>NĐ 145/2025/NĐ-CP; NĐ 178/2025/NĐ-CP; NĐ 34/2026/NĐ-CP</td><td>Phân định thẩm quyền chính quyền địa phương 2 cấp và quy định chi tiết về quy hoạch đô thị, nông thôn.</td></tr>
<tr><td><strong>Thông tư</strong></td><td>TT 16/2025/TT-BXD; TT 43/2025/TT-BXD; TT 17/2025/TT-BXD</td><td>Hồ sơ, bản vẽ, mẫu biểu; định mức và quản lý chi phí lập quy hoạch.</td></tr>
<tr><td><strong>Gia Lai</strong></td><td>QĐ 23/2025/QĐ-UBND ngày 25/9/2025, <strong>đã được sửa đổi bởi QĐ 23/2026/QĐ-UBND ngày 24/4/2026</strong></td><td>Trình tự điều chỉnh cục bộ đối với quy hoạch đã được UBND tỉnh phê duyệt do UBND cấp xã tổ chức lập.</td></tr>
<tr><td><strong>Vĩnh Thịnh</strong></td><td>QĐ 748/QĐ-UBND ngày 12/11/2025</td><td>Hồ sơ gốc phê duyệt Quy hoạch chung xã Vĩnh Thịnh đến năm 2045 — phải ưu tiên đối chiếu khi xử lý hồ sơ trên địa bàn.</td></tr>
</tbody></table>
<div class="alert warn"><span class="alert-icon">⚠️</span><div><strong>Nguyên tắc nguồn:</strong> Cẩm nang Sở Quy hoạch – Kiến trúc TP.HCM (7/2026) chỉ dùng để tham khảo cấu trúc công việc. <strong>Không áp dụng Nghị quyết 260/2025/QH15 hoặc Quyết định 01/2026/QĐ-UBND TP.HCM cho hồ sơ tại Gia Lai.</strong> Khi có khác biệt, ưu tiên văn bản Trung ương đang hiệu lực, quy định của tỉnh Gia Lai và hồ sơ quy hoạch đã được phê duyệt tại Vĩnh Thịnh.</div></div>

<h2 class="sec-title"><span class="roman">3</span>5 câu hỏi phải kiểm tra trước khi nhận một hồ sơ</h2>
<div class="quick-grid">
  <div class="quick-item"><b>01 · Loại quy hoạch?</b><span>QH chung xã, QHCT khu vực xây dựng, QH tổng mặt bằng hay điều chỉnh?</span></div>
  <div class="quick-item"><b>02 · Hồ sơ gốc do ai phê duyệt?</b><span>Đây là chìa khóa xác định đúng thẩm quyền xử lý điều chỉnh.</span></div>
  <div class="quick-item"><b>03 · Ranh giới nằm trong 1 xã?</b><span>Nếu liên quan từ 2 đơn vị hành chính trở lên phải kiểm tra lại cấp tổ chức lập/thẩm quyền.</span></div>
  <div class="quick-item"><b>04 · Có phù hợp QH cấp trên?</b><span>Đối chiếu chức năng đất, chỉ tiêu, giao thông, hạ tầng và quy chuẩn.</span></div>
  <div class="quick-item"><b>05 · Có văn bản phân cấp/ủy quyền?</b><span>Không suy đoán thẩm quyền; phải kiểm tra văn bản còn hiệu lực tại thời điểm xử lý.</span></div>
</div>
<div class="alert danger"><span class="alert-icon">⛔</span><div><strong>Không dùng “điều chỉnh cục bộ” để hợp thức hóa thay đổi lớn</strong> về tính chất, chức năng chính, ranh giới, cấu trúc giao thông chính hoặc chỉ tiêu làm quá tải hạ tầng. Trường hợp đó phải chuyển sang điều chỉnh tổng thể hoặc báo cáo cấp có thẩm quyền.</div></div>

<h2 class="sec-title"><span class="roman">4</span>Sau phê duyệt — việc xã phải quản lý đến cùng</h2>
<div class="cond-grid">
  <div class="cond-card gold"><div class="cond-title gold">📢 Công bố ≤ 15 ngày</div><ul class="cond-list"><li>Quyết định phê duyệt, bản vẽ chính, thuyết minh tóm tắt, quy định quản lý.</li><li>Phạm vi ranh giới, chỉ tiêu chủ yếu và đầu mối cung cấp thông tin.</li></ul></div>
  <div class="cond-card blue"><div class="cond-title blue">🗂️ Hồ sơ giấy + dữ liệu số</div><ul class="cond-list"><li>Lưu bản gốc quyết định, thuyết minh, bản vẽ, báo cáo thẩm định/tiếp thu.</li><li>Lưu PDF; CAD/GIS nếu có; ranh giới, chỉ tiêu và dữ liệu mốc giới phải thống nhất với bản được duyệt.</li></ul></div>
</div>
'''

QHC_STEPS = [
("Xác định căn cứ / sự cần thiết","UBND xã · Phòng Kinh tế","Đối với lập mới: báo cáo xác định sự cần thiết; đối với điều chỉnh: báo cáo rà soát.","⏱ Theo kế hoạch"),
("Rà soát điều kiện","Phòng Kinh tế / đơn vị được giao","Đối chiếu QH cấp trên, hiện trạng, ranh giới, hạ tầng và thẩm quyền.","⏱ Theo quy mô"),
("Kế hoạch · danh mục · vốn","UBND xã","Xác lập kế hoạch triển khai, nguồn kinh phí và mốc công việc.","⏱ Theo quy định"),
("Đề cương · dự toán","Phòng Kinh tế","Lập/thẩm định đề cương, dự toán; xác định sản phẩm đầu ra.","⏱ Theo quy định"),
("Lựa chọn tư vấn","UBND xã / đơn vị được giao","Giao nhiệm vụ hoặc lựa chọn tư vấn theo pháp luật đấu thầu, tài chính.","⏱ Theo quy định"),
("Lập đồ án","Tư vấn / đơn vị được giao","Thuyết minh, bản vẽ, quy định quản lý, dữ liệu số.","⏱ Theo NĐ 178/2025"),
("Lấy ý kiến","UBND xã chủ trì","Cơ quan, tổ chức, chuyên gia, cộng đồng dân cư; tổng hợp đầy đủ ý kiến.","⏱ Cộng đồng 20–30 ngày"),
("Tiếp thu · hoàn thiện","Tư vấn + Phòng Kinh tế","Báo cáo tiếp thu, giải trình và bộ hồ sơ chỉnh sửa.","⏱ Theo hồ sơ"),
("Thẩm định","Cơ quan có thẩm quyền","Kiểm tra pháp lý, QH cấp trên, chỉ tiêu, hạ tầng, ý kiến và hồ sơ số.","⏱ Theo pháp luật"),
("Phê duyệt","Cấp có thẩm quyền","Chỉ trình ký sau khi xác định đúng thẩm quyền tại thời điểm xử lý.","⏱ Theo pháp luật"),
("Công bố · dữ liệu · mốc","UBND xã · Phòng Kinh tế","Đóng dấu, công bố, lưu trữ, cập nhật dữ liệu; tổ chức cắm mốc khi thuộc trường hợp phải cắm.","⏱ Công bố ≤ 15 ngày"),
]
TAB7 = f'''
<div class="part-banner a">🌾 QUY HOẠCH CHUNG XÃ VĨNH THỊNH — QUẢN LÝ &amp; TRIỂN KHAI ĐẾN NĂM 2045</div>
<div class="alert succ"><span class="alert-icon">✅</span><div><strong>Hiện trạng pháp lý:</strong> Xã Vĩnh Thịnh đã có Quy hoạch chung đến năm 2045, phê duyệt theo <strong>QĐ 748/QĐ-UBND ngày 12/11/2025</strong>. Vì vậy công việc thường xuyên của xã là quản lý thực hiện, cung cấp thông tin, kiểm soát dự án/QHCT phù hợp quy hoạch chung và chỉ lập điều chỉnh khi có căn cứ.</div></div>
<h2 class="sec-title"><span class="roman">1</span>Khung quy trình khi phải lập mới / điều chỉnh tổng thể</h2>
{flow(QHC_STEPS, "11 BƯỚC — QUY HOẠCH CHUNG XÃ")}
<h2 class="sec-title"><span class="roman">2</span>Bộ kiểm soát chuyên môn tại Phòng Kinh tế</h2>
<table class="data-table"><thead><tr><th>Nhóm kiểm tra</th><th>Nội dung trọng tâm</th></tr></thead><tbody>
<tr><td>Ranh giới &amp; pháp lý</td><td>Đúng địa giới; đúng hồ sơ gốc; đúng cấp phê duyệt; đúng văn bản phân cấp/ủy quyền nếu có.</td></tr>
<tr><td>Sử dụng đất</td><td>Cơ cấu, chức năng, chỉ tiêu; tương thích quy hoạch cấp trên và nhu cầu phát triển nông thôn.</td></tr>
<tr><td>Hạ tầng xã hội</td><td>Trụ sở, giáo dục, y tế, văn hóa, thể thao, thương mại, không gian công cộng.</td></tr>
<tr><td>Hạ tầng kỹ thuật</td><td>Giao thông, cấp nước, thoát nước, điện, chiếu sáng, thông tin, chất thải, PCCC; đánh giá khả năng tiếp nhận của hạ tầng hiện hữu.</td></tr>
<tr><td>Dữ liệu &amp; quản lý</td><td>Quy định quản lý rõ; bản giấy và dữ liệu số thống nhất; có phương án công bố, cung cấp thông tin và cắm mốc.</td></tr>
</tbody></table>
<div class="alert info"><span class="alert-icon">💡</span><div><strong>Thực hành tại Vĩnh Thịnh:</strong> trước khi đề xuất một QHCT 1/500 hoặc dự án, đối chiếu ngay với QH chung 2045 và bản đồ/bảng chỉ tiêu đã phê duyệt. Đây là lớp kiểm soát đầu tiên để tránh làm hồ sơ sai hướng.</div></div>
'''

ADJ_STEPS = [
("Lập báo cáo rà soát","UBND xã / đơn vị được giao","Rà đồ án gốc, cấp phê duyệt, ranh giới và điều kiện điều chỉnh cục bộ.","⏱ Kiểm soát hồ sơ"),
("Xác định thẩm quyền","UBND xã · Phòng Kinh tế","Kiểm tra hồ sơ gốc, QĐ 23/2025 và QĐ 23/2026 của Gia Lai; chuyển đúng cấp nếu vượt thẩm quyền.","⏱ Trước khi triển khai"),
("Lập hồ sơ điều chỉnh","Tư vấn / đơn vị được giao","Thuyết minh, bản vẽ trước–sau, chỉ tiêu, tác động hạ tầng và pháp lý liên quan.","⏱ Theo quy mô"),
("Lấy ý kiến","UBND xã","Lấy ý kiến đối tượng chịu tác động, cộng đồng và cơ quan liên quan; lập báo cáo tiếp thu.","⏱ Theo pháp luật"),
("Thẩm định","Cơ quan chuyên môn / Hội đồng nếu có","Kiểm tra điều kiện điều chỉnh cục bộ, hạ tầng, chỉ tiêu, hồ sơ và ý kiến.","⏱ Theo pháp luật"),
("Phê duyệt","Cấp có thẩm quyền","Ban hành quyết định khi đủ điều kiện và đúng thẩm quyền.","⏱ Theo pháp luật"),
("Cập nhật · công bố","UBND xã · Phòng Kinh tế","Đồng bộ hồ sơ gốc, bản vẽ, quy định quản lý và dữ liệu; công bố công khai.","⏱ Công bố ≤ 15 ngày"),
]
TAB8 = f'''
<div class="part-banner a">🧭 ĐIỀU CHỈNH CỤC BỘ QUY HOẠCH — ÁP DỤNG TẠI GIA LAI</div>
<div class="alert warn"><span class="alert-icon">⚖️</span><div><strong>Căn cứ địa phương phải dùng:</strong> <strong>QĐ 23/2025/QĐ-UBND tỉnh Gia Lai ngày 25/9/2025</strong> về trình tự điều chỉnh cục bộ đối với quy hoạch đã được UBND tỉnh phê duyệt do UBND cấp xã tổ chức lập, <strong>được sửa đổi, bổ sung bởi QĐ 23/2026/QĐ-UBND ngày 24/4/2026</strong>. Không sử dụng QĐ 01/2026/QĐ-UBND của TP.HCM cho hồ sơ Vĩnh Thịnh.</div></div>
<h2 class="sec-title"><span class="roman">1</span>Quy trình kiểm soát 7 bước</h2>
{flow(ADJ_STEPS, "ĐIỀU CHỈNH CỤC BỘ — GIA LAI")}
<h2 class="sec-title"><span class="roman">2</span>Red flag — khi nào không được đi cục bộ</h2>
<div class="alert danger"><span class="alert-icon">⛔</span><div>Nếu đề xuất làm thay đổi <strong>tính chất, chức năng chính, quy mô ranh giới, cấu trúc giao thông chính</strong>, làm chỉ tiêu dân số/hạ tầng vượt khả năng đáp ứng hoặc không còn phù hợp quy hoạch cấp trên thì phải chuyển sang <strong>điều chỉnh tổng thể hoặc báo cáo cấp có thẩm quyền</strong>.</div></div>
<div class="local-actions"><a class="local-link" href="https://vbpl.vn/gialai/Pages/vbpq-thuoctinh.aspx?ItemID=182417" target="_blank" rel="noopener">↗ QĐ 23/2025/QĐ-UBND trên CSDL VBPL</a></div>
'''

QHCT_STEPS = [
("Báo cáo đề xuất / rà soát","UBND xã / đơn vị được giao","Xác định nhu cầu, phạm vi, mục tiêu, căn cứ QH chung và pháp lý đất/dự án.","⏱ Chuẩn bị"),
("Kế hoạch · kinh phí","UBND xã · Phòng Kinh tế","Kiểm tra phù hợp QH chung/cấp trên; bố trí kinh phí nếu dùng ngân sách.","⏱ Theo quy định"),
("Đề cương · dự toán · tư vấn","Đơn vị được giao","Xác định sản phẩm, chi phí; lựa chọn tư vấn theo quy định.","⏱ Theo quy định"),
("Lập hồ sơ QHCT","Tư vấn","Bản đồ sử dụng đất, không gian kiến trúc cảnh quan, giao thông, hạ tầng, mốc giới, quy định quản lý.","⏱ Theo NĐ 178/2025"),
("Lấy ý kiến","UBND xã / Phòng Kinh tế","Cộng đồng dân cư, cơ quan chuyên môn và đối tượng chịu tác động.","⏱ Cộng đồng 20–30 ngày"),
("Tiếp thu · hoàn thiện","Tư vấn","Báo cáo giải trình và hồ sơ chỉnh sửa.","⏱ Theo hồ sơ"),
("Thẩm định","Phòng Kinh tế / cơ quan có thẩm quyền","Kiểm tra phù hợp QH chung, quy chuẩn, chỉ tiêu, hạ tầng và pháp lý.","⏱ Theo pháp luật"),
("Phê duyệt","Cấp có thẩm quyền","Xác định đúng thẩm quyền trước khi trình ký.","⏱ Theo pháp luật"),
("Công bố · quản lý","UBND xã · Phòng Kinh tế","Lưu trữ, dữ liệu số, cung cấp thông tin, cắm mốc và quản lý xây dựng theo QH.","⏱ Công bố ≤ 15 ngày"),
]
TAB3 = f'''
<div class="part-banner a">🏡 QUY HOẠCH CHI TIẾT KHU VỰC XÂY DỰNG — TRỌNG TÂM 1/500 Ở XÃ</div>
<p class="lead">Đây là nhóm thủ tục có tính thực hành cao tại Vĩnh Thịnh, vì trang quy hoạch chính thức của xã đang công bố các đồ án 1/500 như <strong>khu thể dục thể thao xã</strong> và <strong>nhà văn hóa thôn Vĩnh Định</strong>. QHCT phải bám QH chung xã và quy hoạch cấp trên làm cơ sở.</p>
<h2 class="sec-title"><span class="roman">1</span>Quy trình 9 bước</h2>
{flow(QHCT_STEPS, "QHCT KHU VỰC XÂY DỰNG")}
<h2 class="sec-title"><span class="roman">2</span>Thành phần kỹ thuật cần khóa trước khi trình</h2>
<table class="data-table"><thead><tr><th>Nhóm</th><th>Nội dung tối thiểu</th></tr></thead><tbody>
<tr><td>Pháp lý nền</td><td>QH chung/cấp trên; ranh khu đất; pháp lý đất đai/dự án; văn bản giao nhiệm vụ/chủ trương khi pháp luật yêu cầu.</td></tr>
<tr><td>Bản vẽ</td><td>Tổng mặt bằng sử dụng đất; kiến trúc cảnh quan; giao thông, chỉ giới; hạ tầng kỹ thuật; mốc giới.</td></tr>
<tr><td>Thuyết minh</td><td>Quy mô, tính chất, chỉ tiêu, dân số/người sử dụng, hạ tầng, môi trường, tổ chức thực hiện.</td></tr>
<tr><td>Ý kiến</td><td>Biên bản/tài liệu lấy ý kiến + báo cáo tiếp thu, giải trình.</td></tr>
<tr><td>Dữ liệu số</td><td>PDF và CAD/GIS nếu có; bảng chỉ tiêu, ranh giới, dữ liệu mốc phải thống nhất bản được duyệt.</td></tr>
</tbody></table>
'''

TAB4 = f'''
<div class="part-banner a">🛠️ ĐIỀU CHỈNH CỤC BỘ QHCT KHU VỰC XÂY DỰNG</div>
<p class="lead">Chỉ dùng khi nội dung điều chỉnh còn nằm trong giới hạn cho phép và không làm thay đổi bản chất đồ án. Với hồ sơ Vĩnh Thịnh, phải đối chiếu đồng thời <strong>QH chung xã 2045</strong>, hồ sơ QHCT gốc và quy định Gia Lai hiện hành.</p>
<h2 class="sec-title"><span class="roman">1</span>Quy trình 9 bước</h2>
{flow(QHCT_STEPS, "ĐIỀU CHỈNH QHCT — KIỂM SOÁT NHƯ HỒ SƠ QHCT")}
<div class="alert danger"><span class="alert-icon">⛔</span><div><strong>Điểm dừng bắt buộc:</strong> nếu điều chỉnh làm thay đổi cơ bản chức năng, ranh giới, chỉ tiêu khung hoặc gây quá tải hạ tầng thì không tiếp tục theo thủ tục cục bộ.</div></div>
'''

TAB6 = r'''
<div class="part-banner a">📐 QUY HOẠCH TỔNG MẶT BẰNG — DỰ ÁN QUY MÔ PHÙ HỢP</div>
<p class="lead">Dùng cho dự án đáp ứng điều kiện về quy mô, tính chất và đã có quy hoạch cấp trên làm cơ sở. Đây là thủ tục <strong>chấp thuận bằng văn bản</strong>; trước khi áp dụng tại Vĩnh Thịnh phải kiểm tra đúng thẩm quyền theo quy định đang hiệu lực của Gia Lai.</p>
<div class="flow-phase"><div class="flow-phase-title">📋 QUY TRÌNH KIỂM SOÁT</div><div class="flow-steps">
<div class="flow-step"><div class="step-num">1</div><div class="step-title">Lập hồ sơ</div><div class="step-org">Chủ đầu tư / đơn vị được giao</div><div class="step-detail">Văn bản đề nghị, pháp lý đất/dự án, vị trí, phương án tổng mặt bằng, ý kiến cộng đồng nếu có.</div></div>
<div class="flow-step"><div class="step-num">2</div><div class="step-title">Nộp UBND xã</div><div class="step-org">Bộ phận tiếp nhận</div><div class="step-detail">Kiểm tra thành phần và chuyển cơ quan chuyên môn.</div></div>
<div class="flow-step"><div class="step-num">3</div><div class="step-title">Kiểm tra chuyên môn</div><div class="step-org">Phòng Kinh tế</div><div class="step-detail">QH cấp trên, chỉ tiêu, giao thông, đấu nối hạ tầng, PCCC, môi trường.</div></div>
<div class="flow-step"><div class="step-num">4</div><div class="step-title">Hoàn thiện</div><div class="step-org">Chủ đầu tư</div><div class="step-detail">Bổ sung/chỉnh sửa theo yêu cầu hợp lệ.</div></div>
<div class="flow-step"><div class="step-num">5</div><div class="step-title">Chấp thuận bằng văn bản</div><div class="step-org">Cấp có thẩm quyền</div><div class="step-detail">Không dùng thuật ngữ “quyết định phê duyệt quy hoạch tổng mặt bằng”.</div><div class="step-time">⏱ Khung tham khảo: ≤ 15 ngày từ hồ sơ hợp lệ</div></div>
</div></div>
'''

def sanitize_preserved(html: str) -> str:
    replacements = {
        'Tại TP.HCM, QH phân khu và QHCT đô thị/nông thôn được MIỄN thủ tục nhiệm vụ quy hoạch (NQ 260/2025/QH15) → chỉ dùng Mẫu 05–08 cho 8 thủ tục trong Cẩm nang này. Mẫu 01–04 chỉ tham khảo nếu phát sinh trường hợp phải lập nhiệm vụ quy hoạch riêng (ví dụ theo yêu cầu cấp trên).':
        'Mẫu 05–08 dùng cho hồ sơ thẩm định/phê duyệt QUY HOẠCH. Mẫu 01–04 chỉ sử dụng khi pháp luật hiện hành yêu cầu lập, thẩm định, phê duyệt NHIỆM VỤ quy hoạch đối với trường hợp cụ thể. Luôn kiểm tra quy định đang hiệu lực trước khi đóng gói hồ sơ.',
        'Không áp dụng tại TP.HCM cho QHPK/QHCT (miễn theo NQ 260/2025) — tham khảo nếu có yêu cầu riêng':
        'Chỉ áp dụng khi pháp luật hiện hành yêu cầu thực hiện thủ tục nhiệm vụ quy hoạch',
        'Nếu phát sinh trường hợp phải lập nhiệm vụ quy hoạch (ngoài phạm vi miễn trừ NQ 260/2025), bổ sung Mẫu 01–04 vào bộ hồ sơ':
        'Nếu pháp luật hiện hành yêu cầu lập nhiệm vụ quy hoạch, bổ sung Mẫu 01–04 vào bộ hồ sơ',
        'Tham khảo thêm Quyết định 01/2026/QĐ-UBND để lấy mẫu biểu riêng cho điều chỉnh cục bộ thuộc thẩm quyền UBND Thành phố (Thủ tục 8, trường hợp vượt thẩm quyền xã).':
        'Đối với điều chỉnh cục bộ trên địa bàn Gia Lai, đối chiếu QĐ 23/2025/QĐ-UBND và QĐ 23/2026/QĐ-UBND của UBND tỉnh Gia Lai.',
        'ngoài phạm vi miễn trừ NQ 260/2025':
        'nếu phát sinh theo pháp luật hiện hành',
        'ngoài phạm vi miễn trừ NQ260/2025':
        'nếu phát sinh theo pháp luật hiện hành',
    }
    for a,b in replacements.items():
        html=html.replace(a,b)
    return html

def main():
    html = PATH.read_text(encoding="utf-8")
    html = re.sub(r'<title>.*?</title>', '<title>Quy hoạch nông thôn — Xã Vĩnh Thịnh, tỉnh Gia Lai</title>', html, count=1, flags=re.S)
    html = re.sub(
        r'(<div class="page-header-left">.*?<h1>).*?(</h1>\s*<p>).*?(</p>)',
        r'\1🌾 CẨM NANG THỰC HÀNH QUY HOẠCH NÔNG THÔN — XÃ VĨNH THỊNH, TỈNH GIA LAI\2Tập trung: Quy hoạch chung xã · QHCT khu vực xây dựng · điều chỉnh · hồ sơ · công bố · dữ liệu quy hoạch\3',
        html, count=1, flags=re.S
    )
    avatar = '''<div class="author-avatar" id="avatarWrap">
          <canvas id="avatarCanvas" width="112" height="112" aria-hidden="true"></canvas>
          <img src="assets/nguyen-xuan-nuong.svg" alt="Nguyễn Xuân Nương — Cán bộ xã · Phòng Kinh tế">
        </div>'''
    html, n = re.subn(r'<div class="author-avatar" id="avatarWrap">.*?</div>', avatar, html, count=1, flags=re.S)
    if n != 1:
        raise RuntimeError(f"Could not replace avatar: {n}")
    author = '''<div class="author-info">
          <span class="author-role">Cán bộ xã · Phòng Kinh tế</span>
          <span class="author-name">Nguyễn Xuân Nương</span>
          <span class="author-sub">Xã Vĩnh Thịnh · tỉnh Gia Lai</span>
        </div>'''
    html = re.sub(r'<div class="author-info">.*?</div>', author, html, count=1, flags=re.S)

    bar = '''<div class="tab-bar">
      <div class="tab-btn active" data-tab="tab0" onclick="switchTab('tab0', this)">Tổng quan · Vĩnh Thịnh</div>
      <div class="tab-btn" data-tab="tab7" onclick="switchTab('tab7', this)">QH chung xã</div>
      <div class="tab-btn" data-tab="tab8" onclick="switchTab('tab8', this)">Điều chỉnh QH chung</div>
      <div class="tab-btn" data-tab="tab3" onclick="switchTab('tab3', this)">QHCT khu vực xây dựng</div>
      <div class="tab-btn" data-tab="tab4" onclick="switchTab('tab4', this)">Điều chỉnh QHCT</div>
      <div class="tab-btn" data-tab="tab6" onclick="switchTab('tab6', this)">QH tổng mặt bằng</div>
      <div class="tab-btn" data-tab="tab9" onclick="switchTab('tab9', this)">Checklist & Mẫu biểu</div>
      <div class="tab-btn" data-tab="tab10" onclick="switchTab('tab10', this)">Dữ liệu quy hoạch</div>
    </div>'''
    html, n = re.subn(r'<div class="tab-bar">.*?(?=<div id="tab0" class="tab-content)', bar, html, count=1, flags=re.S)
    if n != 1:
        raise RuntimeError(f"Could not replace tab bar: {n}")

    html = replace_tab(html, "tab0", TAB0, active=True)
    html = replace_tab(html, "tab3", TAB3)
    html = replace_tab(html, "tab4", TAB4)
    html = replace_tab(html, "tab6", TAB6)
    html = replace_tab(html, "tab7", TAB7)
    html = replace_tab(html, "tab8", TAB8)
    for tid in ("tab5","tab2","tab1"):
        html = remove_tab(html, tid)
    html = sanitize_preserved(html)

    css = r'''
/* VĨNH THỊNH LOCAL SCOPE */
.author-avatar{position:relative!important;background:#fff!important}
.author-avatar canvas{display:none!important}
.author-avatar img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 30%;display:block;border-radius:50%}
.local-status-grid{display:grid;grid-template-columns:1.2fr 1fr;gap:12px;margin:10px 0 18px}
.local-status-card{background:linear-gradient(135deg,#fff9df,#fff);border:1px solid #ead89f;border-left:5px solid var(--gold);border-radius:10px;padding:14px 16px;box-shadow:0 5px 18px rgba(80,55,8,.05)}
.local-status-card.redline{border-left-color:var(--red);background:linear-gradient(135deg,#fff1ee,#fff)}
.local-kicker{font-size:9px;letter-spacing:1px;font-weight:900;color:#8b1e1e;text-transform:uppercase;margin-bottom:6px}
.local-big{font-size:15px;line-height:1.35;font-weight:900;color:#171717;margin-bottom:7px}
.local-small{font-size:10.5px;line-height:1.55;color:#5d554c}
.local-link{display:inline-flex;align-items:center;gap:5px;text-decoration:none;color:#7a1218;font-weight:800;font-size:10.5px;border-bottom:1px solid rgba(122,18,24,.25)}
.local-link:hover{border-bottom-color:#7a1218}
.quick-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin:12px 0}
.quick-item{background:#fffdf7;border:1px solid #eadfca;border-top:3px solid var(--gold);border-radius:8px;padding:10px;min-height:100px}
.quick-item b{display:block;color:#7a1218;font-size:10.5px;margin-bottom:6px}
.quick-item span{font-size:10px;line-height:1.48;color:#38332e}
.local-actions{margin:10px 0}
@media(max-width:900px){.local-status-grid{grid-template-columns:1fr}.quick-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:560px){.quick-grid{grid-template-columns:1fr}.local-big{font-size:14px}}
'''
    html = html.replace("</style>", css + "\n</style>", 1)

    html = re.sub(
        r'<div class="brand-footer-name">.*?</div>\s*<p class="brand-footer-desc">.*?</p>',
        '<div class="brand-footer-name">Nguyễn Xuân Nương — Xã Vĩnh Thịnh, tỉnh Gia Lai</div>'
        '<p class="brand-footer-desc">Trang thực hành phục vụ công tác quy hoạch nông thôn tại xã Vĩnh Thịnh. '
        'Ưu tiên văn bản Trung ương đang hiệu lực, quy định của tỉnh Gia Lai và hồ sơ quy hoạch đã được phê duyệt tại địa phương. '
        'Cẩm nang Sở QH–KT TP.HCM (7/2026) chỉ được dùng tham khảo cấu trúc quy trình; không áp dụng cơ chế đặc thù TP.HCM cho hồ sơ tại Gia Lai.</p>',
        html, count=1, flags=re.S
    )

    required = [
        "QĐ 748/QĐ-UBND", "QĐ 23/2025/QĐ-UBND", "QĐ 23/2026/QĐ-UBND",
        "assets/nguyen-xuan-nuong.svg", "Xã Vĩnh Thịnh · tỉnh Gia Lai"
    ]
    for s in required:
        if s not in html:
            raise RuntimeError(f"Missing required local marker: {s}")
    nav_match = re.search(r'<div class="tab-bar">(.*?)</div>\s*(?=<div id="tab0")', html, flags=re.S)
    if not nav_match:
        raise RuntimeError("Could not validate navigation")
    nav = nav_match.group(1)
    if any(f'data-tab="tab{i}"' in nav for i in (1, 2, 5)):
        raise RuntimeError("Urban-only tabs still present in navigation")
    PATH.write_text(html, encoding="utf-8")
    print("Localized NXH page for Vĩnh Thịnh, Gia Lai")

if __name__ == "__main__":
    main()
