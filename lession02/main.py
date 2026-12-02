from doanh_so import (
    best_and_worst,
    chuan_hoa_ma_nv,
    cong_doanh_so,
    dem_dat_kpi,
    dinh_dang_so_phay,
    kiem_tra_so_nguyen_duong,
    make_staff,
    tinh_trung_binh_doanh_so,
    xep_hang_doanh_so,
    xoa_nhan_vien,
)
def in_danh_sach_nv(ds_nv):
    for i in range(len(ds_nv)):
        nv = ds_nv[i]
        print(f"{i + 1}. {nv[0]} | {nv[1]} | {nv[2]} trieu")
def doc_so_nguyen_duong(loi_nhac):
    chuoi = input(loi_nhac).strip()
    hop_le = chuoi.isdigit() or (chuoi.startswith("-") and chuoi[1:].isdigit())
    if not hop_le:
        return None
    so = int(chuoi)
    if not kiem_tra_so_nguyen_duong(so):
        return None
    return so
def xu_ly_chuc_nang_1(ds_nv):
    print("1. Theo thu tu trong bang  2. Xep hang doanh so")
    chon = input("Chon cach xem: ").strip()
    if chon != "1" and chon != "2":
        print("Lua chon khong hop le.")
        return
    if len(ds_nv) == 0:
        print("Chua co nhan vien nao.")
        return
    if chon == "1":
        in_danh_sach_nv(ds_nv)
    else:
        ds_xep_hang = xep_hang_doanh_so(ds_nv)
        in_danh_sach_nv(ds_xep_hang)
def xu_ly_chuc_nang_2(ds_nv):
    print("1. Cong doanh so don moi  2. Xoa nhan vien nghi viec")
    chon = input("Chon cach cap nhat: ").strip()

    if chon == "1":
        ma_nv = chuan_hoa_ma_nv(input("Ma nhan vien: "))
        so_tien = doc_so_nguyen_duong("Doanh so cong them (trieu): ")
        if so_tien is None:
            print("Loi: Doanh so phai la so nguyen duong.")
            return
        _, thong_bao = cong_doanh_so(ds_nv, ma_nv, so_tien)
        print(thong_bao)
    elif chon == "2":
        ma_nv = chuan_hoa_ma_nv(input("Ma nhan vien: "))
        _, thong_bao = xoa_nhan_vien(ds_nv, ma_nv)
        print(thong_bao)
    else:
        print("Lua chon khong hop le.")
def xu_ly_chuc_nang_3(ds_nv):
    if len(ds_nv) == 0:
        print("Chua co nhan vien nao.")
        return
    cao_nhat, thap_nhat = best_and_worst(ds_nv)
    print(f"Cao nhat: {cao_nhat[0]} | {cao_nhat[1]} | {cao_nhat[2]} trieu")
    print(f"Thap nhat: {thap_nhat[0]} | {thap_nhat[1]} | {thap_nhat[2]} trieu")
def xu_ly_chuc_nang_4(ds_nv):
    print("1. So nhan vien dat KPI  2. Doanh so trung binh")
    chon = input("Chon thong ke: ").strip()
    if chon != "1" and chon != "2":
        print("Lua chon khong hop le.")
        return
    if chon == "1":
        nguong = doc_so_nguyen_duong("Nguong KPI (trieu): ")
        if nguong is None:
            print("Loi: Nguong KPI phai la so nguyen duong.")
            return
        if len(ds_nv) == 0:
            print("Chua co nhan vien nao.")
            return
        so_dat = dem_dat_kpi(ds_nv, nguong)
        print(f"Dat KPI {nguong} trieu: {so_dat}/{len(ds_nv)} nhan vien.")
    else:
        if len(ds_nv) == 0:
            print("Chua co nhan vien nao.")
            return
        tb = tinh_trung_binh_doanh_so(ds_nv)
        print(f"Doanh so trung binh: {dinh_dang_so_phay(tb)} trieu")
def main():
    ds_nv = make_staff()
    while True:
        print("\n===== TGDD QUAN 7 - DOANH SO THANG =====")
        print("1. Xem bang doanh so")
        print("2. Cap nhat nhan vien")
        print("3. Cao nhat va thap nhat")
        print("4. Thong ke")
        print("5. Thoat")
        lua_chon = input("Chon chuc nang (1-5): ").strip()
        if lua_chon == "1":
            xu_ly_chuc_nang_1(ds_nv)
        elif lua_chon == "2":
            xu_ly_chuc_nang_2(ds_nv)
        elif lua_chon == "3":
            xu_ly_chuc_nang_3(ds_nv)
        elif lua_chon == "4":
            xu_ly_chuc_nang_4(ds_nv)
        elif lua_chon == "5":
            print("Da chot bang doanh so. Tam biet!")
            break
        else:
            print("Lua chon khong hop le, vui long nhap so tu 1 den 5.")
if __name__ == "__main__":
    main()
