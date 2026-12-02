def make_staff():
    return [
        ["NV01", "Nguyen Hai", 120],
        ["NV02", "Tran Mai", 95],
        ["NV03", "Le Phong", 150],
        ["NV04", "Pham Quynh", 95],
        ["NV05", "Do Khoa", 60],
    ]
def chuan_hoa_ma_nv(ma_nv):
    return ma_nv.strip().upper()
def kiem_tra_so_nguyen_duong(gia_tri):
    if isinstance(gia_tri, bool) or not isinstance(gia_tri, int):
        return False
    return gia_tri > 0
def xep_hang_doanh_so(ds_nv):
    return sorted(ds_nv, key=lambda nv: nv[2], reverse=True)
def cong_doanh_so(ds_nv, ma_nv, so_tien):
    if not kiem_tra_so_nguyen_duong(so_tien):
        return False, "Loi: Doanh so phai la so nguyen duong."
    ma_chuan = chuan_hoa_ma_nv(ma_nv)
    for nv in ds_nv:
        if nv[0].upper() == ma_chuan:
            nv[2] += so_tien
            return True, f"Da cong {so_tien} trieu cho {nv[0]} | {nv[1]} (tong: {nv[2]} trieu)."
    return False, f"Loi: Khong co nhan vien {ma_chuan}"
def xoa_nhan_vien(ds_nv, ma_nv):
    ma_chuan = chuan_hoa_ma_nv(ma_nv)
    for i in range(len(ds_nv)):
        if ds_nv[i][0].upper() == ma_chuan:
            nv_xoa = ds_nv.pop(i)
            return True, f"Da xoa nhan vien {nv_xoa[0]} | {nv_xoa[1]}."
    return False, f"Loi: Khong co nhan vien {ma_chuan}"
def best_and_worst(ds_nv):
    if len(ds_nv) == 0:
        return None, None
    cao_nhat = ds_nv[0]
    thap_nhat = ds_nv[0]
    for i in range(1, len(ds_nv)):
        nv = ds_nv[i]
        doanh_so = nv[2]
        if doanh_so > cao_nhat[2]:
            cao_nhat = nv
        if doanh_so < thap_nhat[2]:
            thap_nhat = nv
    return cao_nhat, thap_nhat
def dem_dat_kpi(ds_nv, nguong_kpi):
    so_dat = 0
    for nv in ds_nv:
        if nv[2] >= nguong_kpi:
            so_dat += 1
    return so_dat
def tinh_trung_binh_doanh_so(ds_nv):
    if len(ds_nv) == 0:
        return None
    tong = 0
    for nv in ds_nv:
        tong += nv[2]
    return tong / len(ds_nv)
def dinh_dang_so_phay(so_thuc):
    chuoi_cham = f"{so_thuc:.1f}"
    return chuoi_cham.replace(".", ",")
