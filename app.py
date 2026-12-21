
import streamlit as st
import pandas as pd

# 1. TAO DU LIEU
data = {
    "Ho_ten": [
        "Nguyen Huynh Tuyet Ngan",
        "Doan Thi Ngoc Tien",
        "Le Dang Quang",
        "Pham Thi Thanh Tam",
        "Hoang Ha Yen Vy",
        "Nguyen Thi Tra My",
        "Tran Thi Quynh Nhu",
        "Le Hoang Nam",
        "Pham Minh Phuoc",
        "Do Pham Thuy Kieu"
    ],

    "Chuyen_can": [9, 8, 7, 9, 8, 6, 9, 7, 8, 10],

    "Giua_ky": [8, 7, 9, 8, 7, 6, 8, 7, 9, 9],

    "Cuoi_ky": [9, 8, 8, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 2. TINH DIEM TONG KET
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 3. XEP LOAI
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. TIEU DE WEB APP
st.title("QUAN LY DIEM SINH VIEN")

st.subheader("1. Bang diem sinh vien")

st.dataframe(
    df,
    use_container_width=True
)

# 5. THONG KE
st.subheader("2. Thong ke ket qua hoc tap")

diem_tb = df["Tong_ket"].mean()

sv_max = df.loc[df["Tong_ket"].idxmax()]

sv_min = df.loc[df["Tong_ket"].idxmin()]

so_sv_dat = (df["Tong_ket"] >= 5).sum()

c1, c2, c3 = st.columns(3)

c1.metric("Diem trung binh", round(diem_tb, 2))

c2.metric("So sinh vien dat", so_sv_dat)

c3.metric("Tong sinh vien", len(df))

st.write("Sinh vien cao nhat:",
         sv_max["Ho_ten"], "-", sv_max["Tong_ket"])

st.write("Sinh vien thap nhat:",
         sv_min["Ho_ten"], "-", sv_min["Tong_ket"])

# 6. CHON SINH VIEN
st.subheader("3. Tra cuu diem sinh vien")

ten_sv = st.selectbox(
    "Chon sinh vien:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Ho ten:", sv["Ho_ten"])

st.write("Chuyen can:", sv["Chuyen_can"])

st.write("Giua ky:", sv["Giua_ky"])

st.write("Cuoi ky:", sv["Cuoi_ky"])

st.write("Tong ket:", sv["Tong_ket"])

st.write("Xep loai:", sv["Xep_loai"])

# 7. BIEU DO
st.subheader("4. Bieu do diem tong ket")

st.bar_chart(
    df.set_index("Ho_ten")["Tong_ket"]
)

# 8. THONG TIN NGUOI TAO
st.caption("Nguoi thuc hien: Nguyen Ngoc Phuong Tuyen - MSSV: 051308001589")
