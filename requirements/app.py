
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Hệ thống tính điểm và xếp loại học lực")

# 1. Danh sach sinh vien
ds = [
    ["Nguyễn Lê Quỳnh Trang", 10, 9, 10],
    ["Trần Thu Trúc", 9, 9, 9],
    ["Hoàng Trần Vĩ Cầm", 8, 9, 9],
    ["Nguyễn Minh Hiếu", 3, 7, 2],
    ["Phạm Hoàng Lam", 10, 7, 6],
    ["Nguyễn Lê Phương Thảo", 6, 7, 9],
    ["Nguyễn Trúc Linh", 3, 10, 3],
    ["Lê Linh Đan", 9, 10, 8],
    ["Lê Đạt Dũng", 4, 5, 6],
    ["Nguyễn Lê Trâm Anh", 4, 5, 6]
]

# 2. Tinh diem va xep loai
ket_qua = []

for nguoi in ds:
    tong_ket = round(
        nguoi[1] * 0.2 +
        nguoi[2] * 0.3 +
        nguoi[3] * 0.5, 2
    )

    if tong_ket >= 8.5:
        xep_loai = "Giỏi"
    elif tong_ket >= 7:
        xep_loai = "Khá"
    elif tong_ket >= 5:
        xep_loai = "Trung bình"
    else:
        xep_loai = "Yếu"

    ket_qua.append(nguoi + [tong_ket, xep_loai])

# 3. Tao bang diem
tieude = [
    "Họ và tên",
    "Điểm chuyên cần",
    "Điểm giữa kỳ",
    "Điểm cuối kỳ",
    "Điểm tổng kết",
    "Xếp loại"
]

df = pd.DataFrame(ket_qua, columns=tieude)

# 4. Thong ke
trung_binh = df["Điểm tổng kết"].mean()
cao_nhat = df.loc[df["Điểm tổng kết"].idxmax()]
thap_nhat = df.loc[df["Điểm tổng kết"].idxmin()]
so_luong_dat = (df["Điểm tổng kết"] >= 5).sum()

# 5. Hien thi thong ke
st.subheader("📊 Thống kê cả lớp")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Số sinh viên", len(df))
col2.metric("Điểm trung bình", f"{trung_binh:.2f}")
col3.metric("Điểm cao nhất",
            f"{cao_nhat['Điểm tổng kết']:.2f}")
col4.metric("Số sinh viên đạt",
            f"{so_luong_dat}/{len(df)}")

st.success(f"🏆 Cao nhất: {cao_nhat['Họ và tên']}")
st.warning(f"Điểm thấp nhất: {thap_nhat['Họ và tên']}")

# 6. Hien thi bang diem
st.subheader("📋 Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# 7. Ve bieu do
st.subheader("📈 Biểu đồ điểm tổng kết")

st.bar_chart(
    df.set_index("Họ và tên")["Điểm tổng kết"]
)

# ==========================
# TRA CỨU BẢNG ĐIỂM BẰNG FOR
# ==========================

st.divider()
st.header("🔍 Tra cứu bảng điểm")

# Xóa khoảng trắng thừa ở tên cột
df.columns = df.columns.astype(str).str.strip()

# Tìm cột họ tên
cot_ten = None

for cot in df.columns:
    if cot.lower() in ["họ tên", "họ và tên",
                       "tên", "tên sinh viên", "họ tên sv"]:
        cot_ten = cot
        break

if cot_ten is None:
    st.error("Không tìm thấy cột họ tên!")
    st.write("Các cột hiện có:", df.columns.tolist())

else:
    ten_tim = st.text_input("Nhập họ tên sinh viên:")

    if st.button("🔎 Tra cứu"):
        if ten_tim.strip() == "":
            st.warning("Vui lòng nhập họ tên!")
        else:
            tim_thay = False

            for i in range(len(df)):
                ho_ten = str(df.iloc[i][cot_ten])

                if ten_tim.strip().lower() in ho_ten.lower():
                    tim_thay = True

                    st.success("Tìm thấy sinh viên!")
                    st.dataframe(df.iloc[[i]])

            if not tim_thay:
                st.error("Không tìm thấy sinh viên!")
st.caption("người tạo ứng dung: Nguyễn Lê Quỳnh Trang - MSSV: 045308003157") 



