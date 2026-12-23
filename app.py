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


def beranda():
    st.title("Welcome To SiBintang 🌟")
    st.subheader("Aplikasi Cek Zodiak & Karakter")
    st.write("Cari tahu zodiak dan sifatmu hanya dengan memasukkan tanggal lahir.")
    st.write("Hasilnya untuk hiburan, ya.")
    if st.button("Mulai cek zodiak", type="primary"):
        st.switch_page(halaman_hitung)


def hitung():
    st.title("Cek Zodiak & Karakter")
    tanggal = st.date_input(
        "Tanggal lahir",
        value=None,
        min_value=date(1900, 1, 1),
        max_value=date.today(),
        format="DD/MM/YYYY",
    )

    if st.button("Cek zodiak"):
        if tanggal is None:
            st.warning("Isi tanggal lahirmu dulu ya❗.")
        else:
            for nama, bulan, hari, sifat in ZODIAK:
                if (tanggal.month, tanggal.day) <= (bulan, hari):
                    st.header(nama)
                    st.info(f"Sifat: {sifat}")
                    break


halaman_beranda = st.Page(beranda, title="Beranda", icon="💌", default=True)
halaman_hitung = st.Page(hitung, title="Hitung Zodiak", icon="🔮")

st.set_page_config(page_title="SiBintang", page_icon="🌟")
st.navigation([halaman_beranda, halaman_hitung]).run()
