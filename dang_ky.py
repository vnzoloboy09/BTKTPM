"""Publisher.
  python dang_ky.py SV001 INT3105 3     gửi thông báo đăng ký mới
  python dang_ky.py --gui-lai           gửi lại thông báo gần nhất (giữ nguyên mã)
  python dang_ky.py --gui-lai <mã>      gửi lại thông báo có mã đó
"""
import json
import sys
import uuid

import pika

from chung import EXCHANGE, doc, ghi, ket_noi

lich_su = doc("da_gui.json", [])
if len(sys.argv) >= 2 and sys.argv[1] == "--gui-lai":
    ung_vien = [t for t in lich_su if len(sys.argv) == 2 or t["ma"] == sys.argv[2]]
    if not ung_vien:
        sys.exit("Không tìm thấy thông báo để gửi lại")
    tb, nhan_lenh = ung_vien[-1], "GỬI LẠI"
elif len(sys.argv) == 4:
    tb = {"ma": uuid.uuid4().hex[:8], "sv": sys.argv[1],
          "mon": sys.argv[2], "tin_chi": int(sys.argv[3])}
    ghi("da_gui.json", lich_su + [tb])
    nhan_lenh = "Đã gửi"
else:
    sys.exit(__doc__)

conn, ch = ket_noi()
ch.confirm_delivery()                       # broker xác nhận đã nhận
ch.basic_publish(
    EXCHANGE, "", json.dumps(tb),
    pika.BasicProperties(message_id=tb["ma"],
                         delivery_mode=2))  # 2 = persistent
conn.close()
print(f"{nhan_lenh} [{tb['ma']}] {tb['sv']} đăng ký {tb['mon']} ({tb['tin_chi']} TC)")
