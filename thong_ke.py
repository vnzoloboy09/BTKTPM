"""Chương trình thêm sau (câu 4). Không phải sửa dang_ky.py."""
from chung import doc, ghi, nhan, tham_so

lop = doc("thong_ke.json", {})


def xu_ly(ma, tb):
    ds = lop.setdefault(tb["mon"], [])
    if tb["sv"] not in ds:           # đếm sinh viên, không đếm số message
        ds.append(tb["sv"])
        ghi("thong_ke.json", lop)
    print("[Thống kê] " + ", ".join(f"{m}: {len(s)} SV" for m, s in lop.items()), flush=True)


nhan("q_thongke", xu_ly, tham_so())
