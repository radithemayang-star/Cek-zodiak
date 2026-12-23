from datetime import date
import streamlit as st

# (nama, bulan akhir, tanggal akhir, sifat)
ZODIAK = [
    ("Capricorn ♑", 1, 19, "Disiplin, tekun, dan ambisius"),
    ("Aquarius ♒", 2, 18, "Mandiri, kreatif, dan unik"),
    ("Pisces ♓", 3, 20, "Lembut, imajinatif, dan penuh empati"),
    ("Aries ♈", 4, 19, "Berani, semangat, dan percaya diri"),
    ("Taurus ♉", 5, 20, "Sabar, realistis, dan setia"),
    ("Gemini ♊", 6, 20, "Ramah, pandai bergaul, dan ingin tahu"),
    ("Cancer ♋", 7, 22, "Penyayang, perhatian, dan sensitif"),
    ("Leo ♌", 8, 22, "Percaya diri, hangat, dan berjiwa pemimpin"),
    ("Virgo ♍", 9, 22, "Teliti, rapi, dan rajin"),
    ("Libra ♎", 10, 22, "Adil, diplomatis, dan suka damai"),
    ("Scorpio ♏", 11, 21, "Fokus, setia, dan penuh tekad"),
    ("Sagittarius ♐", 12, 21, "Optimis, jujur, dan suka petualangan"),
    ("Capricorn ♑", 12, 31, "Disiplin, tekun, dan ambisius"),
]


def gaya():
    st.markdown(
        """
        <style>
        .stApp { background: linear-gradient(160deg, #1b1f4b, #4a2a6b, #8a3f73); }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stSidebar"] { background: #171a40; }
        [data-testid="stSidebar"] span { color: #ffffff; }
        [data-testid="stMain"] h1, [data-testid="stMain"] h3,
        [data-testid="stMain"] p { color: #ffffff; text-align: center; }
        .stButton { display: flex; justify-content: center; }
        .stButton button { background: #ffd166; border: none; border-radius: 30px; padding: 10px 32px; }
        .stButton button p { color: #2b1d4f !important; font-weight: bold; }
        .kartu { background: #ffffff; border-radius: 20px; padding: 24px; text-align: center; margin-top: 16px; }
        .kartu h2 { color: #4a2a6b; }
        .kartu div { color: #333333; font-size: 1.1rem; }
        .bintang { position: fixed; top: -50px; font-size: 28px; pointer-events: none;
                   z-index: 999; opacity: 0; animation: jatuh 3s linear forwards; }
        @keyframes jatuh {
            0% { transform: translateY(0) rotate(0deg); opacity: 1; }
            100% { transform: translateY(110vh) rotate(360deg); opacity: 1; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def hujan_bintang():
    # 30 bintang dengan posisi dan jeda berbeda-beda
    bintang = "".join(
        f'<span class="bintang" style="left:{(i * 37) % 100}%; animation-delay:{(i % 10) * 0.2}s">⭐</span>'
        for i in range(30)
    )
    st.markdown(bintang, unsafe_allow_html=True)


def beranda():
    st.title("Welcome To SiBintang 🌟")
    st.subheader("Aplikasi Cek Zodiak & Karakter")
    st.write("♈ ♉ ♊ ♋ ♌ ♍ ♎ ♏ ♐ ♑ ♒ ♓")
    st.write("Cari tahu zodiak dan sifatmu hanya dengan memasukkan tanggal lahir.")
    st.write("Hasilnya untuk hiburan, ya.")
    if st.button("Mulai cek zodiak ✨"):
        st.switch_page(halaman_hitung)


def hitung():
    st.title("🔮 Cek Zodiak & Karakter")
    tanggal = st.date_input(
        "Tanggal lahir",
        value=None,
        min_value=date(1900, 1, 1),
        max_value=date.today(),
        format="DD/MM/YYYY",
    )

    if st.button("Cek zodiak"):
        if tanggal is None:
            st.warning("Isi tanggal lahirmu dulu ya❗")
        else:
            for nama, bulan, hari, sifat in ZODIAK:
                if (tanggal.month, tanggal.day) <= (bulan, hari):
                    hujan_bintang()
                    st.markdown(
                        f'<div class="kartu"><h2>{nama}</h2><div>{sifat}</div></div>',
                        unsafe_allow_html=True,
                    )
                    break


st.set_page_config(page_title="SiBintang", page_icon="🌟")
gaya()

halaman_beranda = st.Page(beranda, title="Beranda", icon="💌", default=True)
halaman_hitung = st.Page(hitung, title="Hitung Zodiak", icon="🔮")

st.navigation([halaman_beranda, halaman_hitung]).run()