
import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Kalkulator Upah Lembur",
    page_icon="⏱️",
    layout="centered"
)

# Judul aplikasi
st.title("⏱️ Kalkulator Upah Lembur")
st.write(
    "Aplikasi untuk menghitung upah lembur "
    "karyawan berdasarkan jam kerja."
)

st.divider()

# Input data karyawan
st.subheader("Data Karyawan")

nama = st.text_input("Nama Karyawan")

gaji = st.number_input(
    "Gaji Bulanan (Rp)",
    min_value=0,
    value=5000000,
    step=100000
)

jenis_hari = st.selectbox(
    "Jenis Hari Lembur",
    ["Hari Kerja", "Hari Libur"]
)

pola_kerja = st.selectbox(
    "Pola Hari Kerja",
    ["5 Hari Kerja", "6 Hari Kerja"]
)

jam_lembur = st.number_input(
    "Jumlah Jam Lembur",
    min_value=0.0,
    max_value=24.0,
    value=1.0,
    step=0.5
)

st.divider()

# Tombol perhitungan
if st.button("Hitung Upah Lembur", use_container_width=True):

    if not nama.strip():
        st.error("Nama karyawan harus diisi!")

    elif gaji <= 0:
        st.error("Gaji bulanan harus lebih dari nol!")

    elif jam_lembur <= 0:
        st.error("Jam lembur harus lebih dari nol!")

    else:
        # Upah per jam
        upah_per_jam = gaji / 173

        lembur = 0

        if jenis_hari == "Hari Kerja":

            if jam_lembur <= 1:
                lembur = (
                    jam_lembur * 1.5 * upah_per_jam
                )
            else:
                lembur = (
                    1.5 * upah_per_jam
                    + (jam_lembur - 1)
                    * 2 * upah_per_jam
                )

        else:
            if pola_kerja == "5 Hari Kerja":
                if jam_lembur <= 8:
                    lembur = jam_lembur * 2 * upah_per_jam
                elif jam_lembur <= 9:
                    lembur = (
                        8 * 2 * upah_per_jam
                        + (jam_lembur - 8)
                        * 3 * upah_per_jam
                    )
                else:
                    lembur = (
                        8 * 2 * upah_per_jam
                        + 3 * upah_per_jam
                        + (jam_lembur - 9)
                        * 4 * upah_per_jam
                    )

            else:
                if jam_lembur <= 7:
                    lembur = jam_lembur * 2 * upah_per_jam
                elif jam_lembur <= 8:
                    lembur = (
                        7 * 2 * upah_per_jam
                        + (jam_lembur - 7)
                        * 3 * upah_per_jam
                    )
                else:
                    lembur = (
                        7 * 2 * upah_per_jam
                        + 3 * upah_per_jam
                        + (jam_lembur - 8)
                        * 4 * upah_per_jam
                    )

        total_gaji = gaji + lembur

        # Hasil perhitungan
        st.success("Perhitungan berhasil!")

        st.subheader("Hasil Perhitungan")

        st.write(f"**Nama Karyawan:** {nama}")
        st.write(f"**Jenis Hari:** {jenis_hari}")
        st.write(f"**Jam Lembur:** {jam_lembur} jam")

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Upah Per Jam",
                f"Rp {upah_per_jam:,.0f}"
            )

        with col2:
            st.metric(
                "Upah Lembur",
                f"Rp {lembur:,.0f}"
            )

        st.metric(
            "Total Penghasilan",
            f"Rp {total_gaji:,.0f}"
        )

        st.caption(
            "Perhitungan menggunakan dasar upah lembur "
            "1/173 dari upah bulanan."
        )

st.divider()

st.caption(
    "Kalkulator Upah Lembur Karyawan | Python & Streamlit"
)
