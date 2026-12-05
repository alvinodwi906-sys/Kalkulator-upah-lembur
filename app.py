
import streamlit as st
import pandas as pd
from datetime import date
from io import StringIO

# ==========================================
# KONFIGURASI APLIKASI
# ==========================================

st.set_page_config(
    page_title="Overtime Pro | HR Management",
    page_icon="⏱️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F4F7FB;
}

[data-testid="stSidebar"] {
    background: #14243B;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.main-title {
    font-size: 30px;
    font-weight: 800;
    color: #14243B;
    margin-bottom: 3px;
}

.subtitle {
    color: #718096;
    font-size: 14px;
    margin-bottom: 25px;
}

.hero {
    background: linear-gradient(120deg, #14243B, #2563EB);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h2 {
    color: white;
    font-size: 26px;
    margin: 0;
}

.hero p {
    color: #DCE8FF;
    margin-bottom: 0;
}

.result-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #E5EAF2;
    margin-bottom: 15px;
}

.result-label {
    color: #718096;
    font-size: 13px;
}

.result-value {
    color: #14243B;
    font-size: 25px;
    font-weight: 800;
    margin-top: 8px;
}

.total-card {
    background: linear-gradient(120deg, #14243B, #2563EB);
    padding: 25px;
    border-radius: 16px;
    color: white;
}

.total-card h2 {
    color: white;
    font-size: 30px;
}

.total-card p {
    color: #DCE8FF;
}

.section-title {
    color: #14243B;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 15px;
}

div.stButton > button {
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: 700;
    width: 100%;
}

div.stButton > button:hover {
    background: #1D4ED8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "history" not in st.session_state:
    st.session_state.history = []


# ==========================================
# FUNGSI FORMAT RUPIAH
# ==========================================

def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


# ==========================================
# FUNGSI HITUNG LEMBUR
# ==========================================

def hitung_upah(gaji, jam, jenis_hari, pola_kerja):

    upah_per_jam = gaji / 173
    total_lembur = 0

    if jenis_hari == "Hari Kerja":

        jam_pertama = min(jam, 1)
        jam_selanjutnya = max(jam - 1, 0)

        total_lembur = (
            jam_pertama * 1.5 * upah_per_jam
            + jam_selanjutnya * 2 * upah_per_jam
        )

    else:

        if pola_kerja == "5 Hari Kerja":
            batas_pertama = 8
            batas_kedua = 9
            batas_ketiga = 11
        else:
            batas_pertama = 7
            batas_kedua = 8
            batas_ketiga = 10

        bagian_pertama = min(jam, batas_pertama)
        bagian_kedua = min(max(jam - batas_pertama, 0), 1)
        bagian_ketiga = min(max(jam - batas_kedua, 0), batas_ketiga - batas_kedua)

        total_lembur = (
            bagian_pertama * 2 * upah_per_jam
            + bagian_kedua * 3 * upah_per_jam
            + bagian_ketiga * 4 * upah_per_jam
        )

    return upah_per_jam, total_lembur


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# ⏱️ OVERTIME PRO")
    st.caption("HR MANAGEMENT SYSTEM")

    st.divider()

    menu = st.radio(
        "MENU NAVIGASI",
        [
            "🏠 Dashboard",
            "🧮 Kalkulator Lembur",
            "📋 Riwayat Perhitungan",
            "ℹ️ Tentang Aplikasi"
        ]
    )

    st.divider()

    st.caption("OVERTIME PRO v2.0")
    st.caption("Python + Streamlit")


# ==========================================
# DASHBOARD
# ==========================================

if menu == "🏠 Dashboard":

    st.markdown(
        '<div class="main-title">Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Ringkasan sistem perhitungan upah lembur karyawan.</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero">
        <h2>Selamat Datang di Overtime Pro 👋</h2>
        <p>Kelola dan hitung upah lembur karyawan dengan lebih mudah,
        cepat, dan terstruktur.</p>
    </div>
    """, unsafe_allow_html=True)

    jumlah = len(st.session_state.history)

    total_nominal = sum(
        item["Upah Lembur"]
        for item in st.session_state.history
    )

    karyawan = len(set(
        item["Nama Karyawan"]
        for item in st.session_state.history
    ))

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Perhitungan", jumlah)
    col2.metric("Karyawan Tercatat", karyawan)
    col3.metric("Total Upah Lembur", rupiah(total_nominal))

    st.markdown("### 📊 Aktivitas Terbaru")

    if st.session_state.history:

        df = pd.DataFrame(st.session_state.history)

        st.dataframe(
            df.tail(5),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "Belum ada data perhitungan. "
            "Silakan buka menu Kalkulator Lembur."
        )

    st.markdown("### ⚡ Fitur Aplikasi")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        **🧮 Perhitungan Otomatis**

        Menghitung upah lembur berdasarkan
        gaji bulanan dan jumlah jam kerja.
        """)

        st.markdown("""
        **📋 Riwayat Perhitungan**

        Menyimpan hasil perhitungan
        selama sesi aplikasi berjalan.
        """)

    with c2:
        st.markdown("""
        **📊 Dashboard Ringkasan**

        Menampilkan jumlah perhitungan
        dan total upah lembur.
        """)

        st.markdown("""
        **📥 Download Laporan**

        Mengunduh data perhitungan
        dalam format CSV.
        """)


# ==========================================
# KALKULATOR LEMBUR
# ==========================================

elif menu == "🧮 Kalkulator Lembur":

    st.markdown(
        '<div class="main-title">Kalkulator Upah Lembur</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Masukkan data karyawan untuk menghitung upah lembur.</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="section-title">👤 Informasi Karyawan</div>',
                unsafe_allow_html=True)

    with st.form("form_lembur"):

        col1, col2 = st.columns(2)

        with col1:
            nama = st.text_input(
                "Nama Karyawan",
                placeholder="Contoh: Andi Pratama"
            )

            gaji = st.number_input(
                "Upah Sebulan (Rp)",
                min_value=0,
                value=5000000,
                step=100000
            )

        with col2:
            tanggal = st.date_input(
                "Tanggal Lembur",
                value=date.today()
            )

            pola = st.selectbox(
                "Pola Hari Kerja",
                ["5 Hari Kerja", "6 Hari Kerja"]
            )

        st.markdown("---")

        st.markdown(
            '<div class="section-title">⏰ Informasi Lembur</div>',
            unsafe_allow_html=True
        )

        col3, col4 = st.columns(2)

        with col3:
            jenis = st.selectbox(
                "Jenis Hari Lembur",
                [
                    "Hari Kerja",
                    "Hari Istirahat / Libur Resmi"
                ]
            )

        with col4:
            jam = st.number_input(
                "Jumlah Jam Lembur",
                min_value=0.0,
                max_value=24.0,
                value=1.0,
                step=0.5
            )

        submit = st.form_submit_button(
            "🧮 HITUNG UPAH LEMBUR",
            use_container_width=True
        )

    if submit:

        batas_jam = 4 if jenis == "Hari Kerja" else (
            11 if pola == "5 Hari Kerja" else 10
        )

        if not nama.strip():
            st.error("Nama karyawan wajib diisi.")

        elif gaji <= 0:
            st.error("Upah bulanan harus lebih dari nol.")

        elif jam <= 0:
            st.error("Jumlah jam lembur harus lebih dari nol.")

        elif jam > batas_jam:
            st.error(
                f"Jumlah jam melebihi batas simulasi "
                f"untuk pilihan ini ({batas_jam} jam)."
            )

        else:

            upah_per_jam, upah_lembur = hitung_upah(
                gaji,
                jam,
                jenis,
                pola
            )

            total = gaji + upah_lembur

            data = {
                "Tanggal": tanggal.strftime("%d-%m-%Y"),
                "Nama Karyawan": nama,
                "Upah Sebulan": gaji,
                "Jenis Hari": jenis,
                "Pola Kerja": pola,
                "Jam Lembur": jam,
                "Upah Per Jam": round(upah_per_jam),
                "Upah Lembur": round(upah_lembur),
                "Total Penghasilan": round(total)
            }

            st.session_state.history.append(data)

            st.success("Perhitungan berhasil dilakukan!")

            st.markdown("### 📊 Hasil Perhitungan")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">Nama Karyawan</div>
                        <div class="result-value">{nama}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with col2:
                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">Upah Per Jam</div>
                        <div class="result-value">{rupiah(upah_per_jam)}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            col3, col4 = st.columns(2)

            with col3:
                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">Jumlah Jam Lembur</div>
                        <div class="result-value">{jam:g} Jam</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with col4:
                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">Upah Lembur</div>
                        <div class="result-value">{rupiah(upah_lembur)}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.markdown(
                f"""
                <div class="total-card">
                    <p>TOTAL PENGHASILAN</p>
                    <h2>{rupiah(total)}</h2>
                    <p>Upah bulanan + upah lembur</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            with st.expander("Lihat Rincian Perhitungan"):
                st.write(f"Upah sebulan: {rupiah(gaji)}")
                st.write(f"Upah per jam: {rupiah(upah_per_jam)}")
                st.write(f"Jumlah jam lembur: {jam:g} jam")
                st.write(f"Upah lembur: {rupiah(upah_lembur)}")
                st.write(f"Total penghasilan: {rupiah(total)}")


# ==========================================
# RIWAYAT PERHITUNGAN
# ==========================================

elif menu == "📋 Riwayat Perhitungan":

    st.markdown(
        '<div class="main-title">Riwayat Perhitungan</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Daftar hasil perhitungan upah lembur karyawan.</div>',
        unsafe_allow_html=True
    )

    if st.session_state.history:

        df = pd.DataFrame(st.session_state.history)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        csv = df.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            "📥 Download Laporan CSV",
            data=csv,
            file_name="laporan_upah_lembur.csv",
            mime="text/csv",
            use_container_width=True
        )

        if st.button("🗑️ Hapus Semua Riwayat"):
            st.session_state.history = []
            st.rerun()

    else:
        st.info("Belum ada riwayat perhitungan.")


# ==========================================
# TENTANG APLIKASI
# ==========================================

elif menu == "ℹ️ Tentang Aplikasi":

    st.markdown(
        '<div class="main-title">Tentang Aplikasi</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    ### ⏱️ Overtime Pro

    Overtime Pro merupakan aplikasi kalkulator upah lembur
    karyawan berbasis web yang dibuat menggunakan Python
    dan Streamlit.

    ### 🎯 Tujuan Aplikasi

    - Mempermudah proses perhitungan upah lembur.
    - Mengurangi kesalahan perhitungan manual.
    - Menyediakan rincian hasil perhitungan.
    - Membantu pencatatan data lembur karyawan.

    ### 💻 Teknologi

    | Teknologi | Fungsi |
    |---|---|
    | Python | Bahasa pemrograman |
    | Streamlit | Tampilan aplikasi web |
    | Pandas | Pengolahan data |
    | CSV | Ekspor laporan |

    ### 📖 Dasar Perhitungan

    Mengacu pada ketentuan perhitungan upah lembur
    dalam PP Nomor 35 Tahun 2021.

    **Catatan:** Aplikasi ini merupakan simulasi
    pembelajaran dan bukan sistem penggajian resmi.
    """)
