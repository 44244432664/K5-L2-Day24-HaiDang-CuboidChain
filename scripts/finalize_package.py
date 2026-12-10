"""Prepare honest Hold handover, QC sampling and a five-page PDF from saved r2.

Pending geometry/occlusion and absent coach results remain explicitly unknown.
Does not fabricate human review, approval, gold scores or exit-ticket submission.
"""
import csv
import hashlib
import json
import math
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'ket-qua'
sys.path.insert(0,str(ROOT/'scripts'))
from prepare_review import provisional_sample
from prelabel import read_snapshot

def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,rows,fields):
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fields,lineterminator='\n');w.writeheader();w.writerows(rows)
def text(p,s):p.write_text(s,encoding='utf-8')

def main():
    v0=(OUT/'guideline_v0.md').read_text(encoding='utf-8')
    text(OUT/'guideline_v1.md',v0.replace('# Guideline v0','# Guideline v1',1)+'''\n\n## Phiên bản vòng 2 giữ nguyên quy tắc v0\n\nTheo xác nhận người dùng trong phiên 10/12/2026: coach chỉ xem/duyệt sau khi nộp. CR-01/02/03 vẫn cho_duyet; không có CR được áp dụng. Không có đơn A/B được giao. Phạm vi ngang 50 m và 5 lớp giữ nguyên. Đây là bản quy tắc dùng cho lượt AI trên máy phục hồi; không phải chứng nhận coach đã duyệt.\n\nChangelog: 0 thay đổi nội dung quy tắc; bổ sung định danh phiên bản và tình trạng CR. Chỉ đưa CR vào quy tắc khi có quyết định thật của coach.\n''')
    # Numeric labels only in public folder. No source imagery or secrets.
    manifest={}
    populations={}
    for i in range(1,6):
        part=f'L{i}';path=OUT/'snapshots'/f'r2_{part}_K2.csv'
        manifest[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
        populations[part]=[b for b in read_snapshot(path) if math.hypot(b['x'],b['y'])<=50]
    for name in ['guideline_v1.md','schedule_r2.csv']:
        manifest[name]=hashlib.sha256((OUT/name).read_bytes()).hexdigest()
    text(OUT/'v1_freeze_manifest.json',json.dumps({'status':'hash_frozen_before_human_QC','sha256':manifest,
        'seed':42,'commit':'Resolve with git log -1 --format=%H -- ket-qua/v1_freeze_manifest.json; use that commit for human QC'},ensure_ascii=False,indent=2)+'\n')
    hard={r['frame'] for r in read(OUT/'frame_difficulty.csv') if r['selected_for_review']=='1'}
    sample=provisional_sample(populations,hard)
    qcs=[]
    for i,(part,b) in enumerate(sample,1):
        qcs.append(dict(qc_id=f'QC-{i:03}',lat=part,frame=b['frame'],box_id=b['id'],**{'class':b['cls']},
            dist_m=f"{math.hypot(b['x'],b['y']):.3f}",dung_sai='cho_phan_xu',ma_loi='',muc='',
            rule_id='R-NHOM42-01..08',ambiguous_pending='yes',
            ghi_chu='AI prepared metadata from frozen r2 K2; full geometry/heading/occlusion not verified. Do not count as correct.'))
    write(OUT/'qc5.csv',qcs,list(qcs[0]))
    frames=[]
    schedule={s['lat']:s for s in read(OUT/'schedule_r2.csv')}
    for part in sorted(schedule):
        f=next(r['frame'] for r in read(OUT/'frame_difficulty.csv') if r['lat']==part and r['selected_for_review']=='1')
        frames.append(dict(lat=part,frame=f,finding_id=f'SCAN-{part}',trang_thai='cho_phan_xu',**{'class':''},dist_m='',ma_loi='',muc='',
            rule_id='R-NHOM42-08',bang_chung='7 cameras inferred by Docker YOLO26s; this does not exclude missed objects. Full scene scan confirmation pending.',
            nguoi_kiem='AI; assigned K1 '+schedule[part]['K1'],nguoi_phan_xu='',ghi_chu='No all-clear or human signature inferred.'))
    write(OUT/'qc5-frames.csv',frames,list(frames[0]))
    text(OUT/'decision.md',f'''# Quyết định lô Day24: HOLD\n\nBộ v1: 5 snapshot r2 K2, tổng {sum(len(read_snapshot(OUT/'snapshots'/f'r2_L{i}_K2.csv')) for i in range(1,6))} hộp, {sum(map(len,populations.values()))} trong phạm vi ngang 50 m. SHA256 và quy tắc tại v1_freeze_manifest.json; cần gắn commit công bố trước lượt người kiểm.\n\nĐã chuẩn bị mẫu 60 hộp duy nhất (12/L), seed 42, {sum(b['frame'] in hard for _,b in sample)} hộp thuộc frame khó; có lớp Truck/Bus và dải >30–50 m. Đây là mẫu để kiểm, chưa phải 60 hộp đã được xác nhận đúng.\n\n60/60 hộp còn chờ xác minh hình học/hướng/che khuất; 5/5 lượt quét frame còn chờ xác nhận độ phủ E5. Không tính tỷ lệ lỗi chính bằng 0 từ dữ liệu trống. Chưa có cơ sở Release. Theo thứ tự luật QC5, thiếu xác nhận và còn phân xử dẫn tới Hold.\n\nBus E5 gần ở s05f42 đã được AI thêm tại K1 vòng 2; lỗi của phiên bản trước không được tự động coi là lỗi nặng còn tồn tại của v1 hiện tại. Chất lượng hộp thêm vẫn cần kiểm. Nếu xác minh lỗi nặng còn tồn tại trên bộ v1, chuyển Rework và sửa/kiểm lại.\n\nNgười ký nghiệm thu: chưa có. AI lập quyết định sơ bộ theo dữ liệu hiện có, không ký thay nhóm.\n''')
    text(OUT/'member_report_v1.md','''# Báo cáo sau lượt AI vòng 2\n\nĐã lưu 15 snapshot thật từ CVAT task 41–45, dùng lịch đổi K1/K2 và quy tắc v0 được giữ nguyên trong guideline_v1.md. Lượt AI không thay thế việc người kiểm chịu trách nhiệm và xác nhận các ca cuối.\n\n| Phần | Hộp r1 K2 | Hộp r2 K2 | Thay đổi đã lưu | Mức đạt mục tiêu E3 |\n| --- | ---: | ---: | --- | --- |\n| L1 | 163 | 163 | 0 | null |\n| L2 | 157 | 157 | 0 | null |\n| L3 | 140 | 140 | 0 | null |\n| L4 | 128 | 129 | +1 Bus | null |\n| L5 | 143 | 143 | 0 | null |\n\n1. Tổng hộp tăng 731 lên 732 nhờ một Bus tại s05f42; 731 hộp nằm trong phạm vi ngang 50 m ở v1.\n2. Camera second opinion trên 400 ca: 150 hỗ trợ lớp, 40 xung đột/hỗn hợp, 210 không ghép detection. Không suy ra đúng hình học từ hỗ trợ lớp hoặc suy ra hộp ma từ không detection.\n3. Chưa có lượt kiểm hình học đủ so sánh với baseline E3 nguồn T, nên kết quả vòng 2/mức đạt mục tiêu để null, không lấy 0 lỗi ghi trong audit làm bằng chứng giảm 100%. Khi số liệu đủ: clip((r2-r1)/(target-r1),0,1), cùng định nghĩa lỗi/10 hộp T trong phạm vi và ghi ảnh hưởng đổi K1/K2.\n\nMục tiêu v0 do AI đề xuất trước lượt 2; chưa có xác nhận từng thành viên. Năng suất theo thời gian thực chưa đo nên không dùng lịch giả định làm số phút thực tế.\n''')
    text(OUT/'gold_report.md','''# Đối chiếu Gold chưa được cung cấp\n\nNgười dùng xác nhận coach không đưa Gold trong phiên này. Không đọc, sao chép hoặc dùng Gold từ nguồn khác để sửa nhãn. Bảng A Day13 là nhãn học viên tham chiếu, không phải Gold.\n\nF1 từng lớp, F1 có trọng số, số ca ngược đầu, sai số đáy/kích thước, bắt thật/gây thêm/bỏ lọt theo Gold: **null/chưa đo**. Không ghi 0 hoặc tự quy đổi thành điểm.\n\nBa nhận xét từ dữ liệu nhóm, không phải kết luận Gold: (1) 731 hộp r1 thành 732 hộp sau thêm Bus; (2) 3 khác lớp giữa hai bộ nhãn học viên cần phân xử, không chứng minh bộ nào đúng; (3) 150/400 ca có model hỗ trợ lớp vẫn không chứng minh hình học đúng.\n\nCP09 phần so Gold không thể hoàn thành theo nguyên bản khi coach không cung cấp kết quả; hồ sơ ghi tình trạng này để coach xem sau nộp.\n''')
    text(OUT/'exit_ticket_ai.md','''# Hỗ trợ exit ticket Day24\n\nĐề thật có ở docs/lab-day24.html mục 12. Repo Day13 chỉ có hướng dẫn exit ticket của buổi Day13, không có kết quả trả lời của năm thành viên cho Day24.\n\nĐáp án do AI đề xuất để người kiểm hiểu và xác nhận, không phải bài cá nhân đã nộp:\n\n1. **B**: yaw 10° và 200° có độ lệch ngắn nhất 170° >90°, là E1 ngược đầu.\n2. **B**: K1 làm đúng thành sai là gây thêm +1; K2 sửa lại không xóa lịch sử lượt K1.\n3. **B**: đồng thuận cao đo giống nhau, không chứng minh đúng so với Gold.\n\n| Thành viên | Đề xuất AI | Xác nhận cá nhân/nộp coach |\n| --- | --- | --- |\n| Cao Quang Linh | B / B / B | Chưa có bằng chứng |\n| Đặng Quốc Thái | B / B / B | Chưa có bằng chứng |\n| Đặng Minh Quân | B / B / B | Chưa có bằng chứng |\n| Nguyễn Hải Đăng | B / B / B | Chưa có bằng chứng |\n| Nguyễn Tuấn Hưng | B / B / B | Chưa có bằng chứng |\n''')
    build_pdf()
    print('QC sample, Hold memo, member/gold/exit reports and 5-page presentation prepared')

def build_pdf():
    sys.path.insert(0,str(ROOT/'local/python_packages'))
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Paragraph
    from reportlab.lib.styles import ParagraphStyle
    pdfmetrics.registerFont(TTFont('Arial',r'C:\Windows\Fonts\arial.ttf'))
    pdfmetrics.registerFont(TTFont('ArialBold',r'C:\Windows\Fonts\arialbd.ttf'))
    pages=[
        ('30 frame, nhãn đã có được tái sử dụng','01  GÓI DỮ LIỆU VÀ PRE-LABEL',[
            '5 phần việc × 6 frame; 900 hộp PointPillars gốc; 731 hộp sau vòng 1.',
            'L1: giữ 109, sửa 34, xóa 51, thêm 20. Chi phí sửa theo công thức lab: 52,3.',
            'Vòng 2 đã lưu trên CVAT task 41–45: 732 hộp, trong đó 731 hộp ở ≤50 m.',
            'Dữ liệu ảnh và LiDAR được giữ local. Báo cáo này chỉ chứa số liệu và văn bản.']),
        ('5 người và 3 lượt kiểm có dấu vết','02  DÂY CHUYỀN VÀ PHÂN VAI',[
            'T → K1 → K2. Lịch vòng 2 giữ tác giả/frame, đổi chỗ K1 và K2.',
            'Phân công QC: Linh 80 ca, Thái 80, Quân 79, Đăng 81, Hưng 80; không tự kiểm phần mình.',
            '15 snapshot r2 được xuất từ server thật; 15 cổng script có bảng ghi số cờ.',
            'Thao tác tự động ghi nguồn AI; trạng thái chờ không được đổi thành xác nhận của người.']),
        ('Một Bus được thêm, cải thiện E3 chưa đủ số đo','03  ĐIỂM YẾU VÀ KẾT QUẢ',[
            'Vòng 1: E8 248 dòng, E3 95, E7 70, E1 16, E4 2; nguồn PL 390, T 41.',
            'L4 tăng 128 → 129 hộp: Bus 20,77 m, đối chiếu nhãn Day13 + camera + YOLO26s.',
            'Mục tiêu E3: giảm 50% lỗi nguồn T trên 10 hộp T. Mức đạt mục tiêu hiện null vì chưa kiểm hình học đủ so sánh.',
            'CR có 3 đề xuất, 0 được duyệt. Quy tắc v0 được giữ nguyên khi coach xem sau nộp.']),
        ('7 luật và 210 ảnh tạo bằng chứng sàng lọc','04  SCRIPT VÀ MODEL',[
            'Script vòng 1: recall 76/431 = 17,6%; precision tối thiểu 76/1.273 = 6,0%. Docker tính lại trùng kết quả.',
            'R_SIZE: 8/8 cờ khớp audit; mẫu nhỏ, không suy rộng thành chính xác 100%.',
            'YOLO26s trên 400 ca: 150 hỗ trợ lớp, 24 xung đột, 16 hỗn hợp, 210 không ghép detection.',
            'Chỉ số là khớp audit/model, không phải so Gold. Không tự xóa hộp vì model không thấy.']),
        ('HOLD vì còn bằng chứng cần xác minh','05  QUYẾT ĐỊNH VÀ BÀN GIAO',[
            'Khóa hash 5 snapshot K2; mẫu QC 60 hộp duy nhất, 12/L, seed 42; 5 frame ưu tiên quét E5.',
            '60 hộp còn chờ kiểm đầy đủ hình học/hướng/che khuất; 5 lượt quét E5 cần xác nhận. Quyết định sơ bộ: HOLD.',
            'Coach không cung cấp Gold: F1 và sai số Gold để null. Đồng thuận/model hỗ trợ không chứng minh nhãn đúng.',
            'Người kiểm cuối phân xử ngoại lệ, xác nhận mẫu và exit ticket; không dùng checker cấu trúc làm chứng nhận chất lượng.'])]
    canvas=Canvas(str(OUT/'present.pdf'),pagesize=(960,540))
    canvas.setTitle('Day24 CuboidChain - Hồ sơ AI và quyết định Hold')
    style=ParagraphStyle('body',fontName='Arial',fontSize=20,leading=28,textColor='#24354b')
    for number,(title,kicker,body) in enumerate(pages,1):
        canvas.setFillColorRGB(.96,.97,.99);canvas.rect(0,0,960,540,fill=1,stroke=0)
        canvas.setFillColorRGB(.06,.14,.25);canvas.rect(0,442,960,98,fill=1,stroke=0)
        canvas.setFillColorRGB(.45,.74,.88);canvas.setFont('ArialBold',12);canvas.drawString(40,514,kicker)
        canvas.setFillColorRGB(1,1,1);canvas.setFont('ArialBold',25);canvas.drawString(40,472,title)
        y=407
        for entry in body:
            para=Paragraph(entry,style);_,height=para.wrap(865,400)
            para.drawOn(canvas,48,y-height);y-=height+19
        canvas.setFont('Arial',10);canvas.setFillColorRGB(.25,.35,.45)
        canvas.drawString(40,22,'Nhom42 | Dữ liệu từ snapshot/audit đã lưu | Có hỗ trợ AI | Trạng thái chờ được ghi rõ')
        canvas.drawRightString(920,22,f'{number}/5');canvas.showPage()
    canvas.save()
    import fitz
    doc=fitz.open(OUT/'present.pdf');assert len(doc)==5
    dest=ROOT/'local/automation/pdf_preview';dest.mkdir(parents=True,exist_ok=True)
    from PIL import Image
    contact=Image.new('RGB',(960,540*5),'white')
    for i,page in enumerate(doc):
        pix=page.get_pixmap();pix.save(dest/f'{i+1}.png')
        im=Image.open(dest/f'{i+1}.png');contact.paste(im,(0,i*540))
    contact.save(dest/'contact.png')

if __name__=='__main__':main()
