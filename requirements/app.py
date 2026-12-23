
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

# 8. Thong ke xep loai
st.subheader("📊 Thống kê xếp loại")
st.write(df["Xếp loại"].value_counts())

# 9. Tai bang diem
csv = df.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="📥 Tải bảng điểm",
    data=csv,
    file_name="bang_diem.csv",
    mime="text/csv"
)


