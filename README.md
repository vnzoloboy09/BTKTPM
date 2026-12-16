## Chạy

    docker run -d --name rabbit -p 5672:5672 -p 15672:15672 rabbitmq:4-management
    pip install pika

Mỗi consumer chạy ở một cửa sổ riêng:

    python email_sv.py
    python hoc_phi.py
    python thoi_khoa_bieu.py
    python thong_ke.py                  # câu 4

Gửi thông báo:

    python dang_ky.py SV001 INT3105 3
    python dang_ky.py --gui-lai         # gửi lại thông báo gần nhất

Tùy chọn để làm thí nghiệm: `--hang-doi q_chung` (câu 2), `--tam` (câu 3),
`hoc_phi.py --khong-loc` (câu 5). Trạng thái lưu trong thư mục `data/`; xóa đi để làm lại từ đầu.
