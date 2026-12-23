
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Hệ thống tính điểm và xếp loại học lực")

# 1. Dữ liệu sinh viên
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

# 2. Tính điểm tổng kết
ket_qua = []

for nguoi in ds:
    tong_ket = round(
        nguoi[1] * 0.2 +
        nguoi[2] * 0.3 +
        nguoi[3] * 0.5, 2
    )

    # 3. Xếp loại
    if tong_ket >= 8.5:
        xep_loai = "Giỏi"
    elif tong_ket >= 7:
        xep_loai = "Khá"
    elif tong_ket >= 5:
        xep_loai = "Trung bình"
    else:
        xep_loai = "Yếu"

    ket_qua.append(nguoi + [tong_ket, xep_loai])

# 4. Tạo bảng dữ liệu
tieude = [
    "Họ và tên",
    "Điểm chuyên cần",
    "Điểm giữa kỳ",
    "Điểm cuối kỳ",
    "Điểm tổng kết",
    "Xếp loại"
]

df = pd.DataFrame(ket_qua, columns=tieude)

# 5. Thống kê
trung_binh = df["Điểm tổng kết"].mean()
cao_nhat = df.loc[df["Điểm tổng kết"].idxmax()]
thap_nhat = df.loc[df["Điểm tổng kết"].idxmin()]
so_luong_dat = (df["Điểm tổng kết"] >= 5).sum()

# 6. Hiển thị thống kê
st.subheader("📊 Thống kê cả lớp")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Tổng số sinh viên", len(df))
col2.metric("Điểm trung bình", f"{trung_binh:.2f}")
col3.metric("Điểm cao nhất", f"{cao_nhat['Điểm tổng kết']:.2f}")
col4.metric("Số sinh viên đạt", f"{so_luong_dat}/{len(df)}")

st.write(f"🏆 Sinh viên cao điểm nhất: {cao_nhat['Họ và tên']}")
st.write(f"Sinh viên thấp điểm nhất: {thap_nhat['Họ và tên']}")
st.write(f"Điểm thấp nhất: {thap_nhat['Điểm tổng kết']:.2f}")

# 7. Hiển thị bảng điểm
st.subheader("📋 Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 8. Vẽ biểu đồ
st.subheader("📈 Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(
    df["Họ và tên"],
    df["Điểm tổng kết"],
    color="skyblue"
)

ax.set_title("Biểu đồ tổng kết của 10 sinh viên")
ax.set_xlabel("Tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 9. Tải bảng điểm
st.subheader("📥 Tải bảng điểm")

csv = df.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="Tải bảng điểm CSV",
    data=csv,
    file_name="bang_diem_sinh_vien.csv",
    mime="text/csv"
)
st.caption("người tạo ứng dụng: Nguyễn Lê Quỳnh Trang - MSSV: 045308003157")
