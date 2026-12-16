from chung import nhan, tham_so


def xu_ly(ma, tb):
    print(f"[Email] Đã gửi email cho {tb['sv']}: môn {tb['mon']} [{ma}]", flush=True)


nhan("q_email", xu_ly, tham_so())
