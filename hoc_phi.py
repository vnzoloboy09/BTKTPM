from chung import doc, ghi, nhan, tham_so

DON_GIA = 500_000  # đồng / tín chỉ

args = tham_so(lambda p: p.add_argument(
    "--khong-loc", action="store_true", help="không lọc thông báo trùng (câu 5)"))

# tổng tiền và danh sách mã đã xử lý nằm chung một file, được ghi cùng một lúc
so = doc("hoc_phi.json", {"tong": {}, "da_xu_ly": []})


def xu_ly(ma, tb):
    sv = tb["sv"]
    if not args.khong_loc and ma in so["da_xu_ly"]:
        print(f"[Học phí] TRÙNG [{ma}] bỏ qua. {sv} vẫn: {so['tong'][sv]:,}đ", flush=True)
        return
    so["tong"][sv] = so["tong"].get(sv, 0) + tb["tin_chi"] * DON_GIA
    so["da_xu_ly"].append(ma)
    ghi("hoc_phi.json", so)
    print(f"[Học phí] [{ma}] {sv} +{tb['tin_chi']} TC => tổng {so['tong'][sv]:,}đ", flush=True)


nhan("q_hocphi", xu_ly, args)
