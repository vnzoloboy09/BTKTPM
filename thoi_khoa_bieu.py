from chung import doc, ghi, nhan, tham_so

lich = doc("tkb.json", {})


def xu_ly(ma, tb):
    ds = lich.setdefault(tb["sv"], [])
    if tb["mon"] not in ds:          # thêm 2 lần cùng một môn cũng không đổi
        ds.append(tb["mon"])
        ghi("tkb.json", lich)
    print(f"[TKB] {tb['sv']}: {', '.join(ds)}", flush=True)


nhan("q_tkb", xu_ly, tham_so())
