import streamlit as st
from supabase import create_client

st.set_page_config(page_title="V03 - Najam opreme", page_icon="🛠️")

@st.cache_resource
def init_connection():
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
    return create_client(url, key)

db = init_connection()

st.title("🛠️ Najam opreme")
st.subheader("Šifra varijante: V03")
st.write("Unesite broj dana i cijenu najma po danu. Za 3 ili više dana ostvarujete 10% popusta.")

dani = st.number_input(
    "Broj dana najma (dani):",
    min_value=0,
    value=3,
    step=1,
    help="Unesite cijeli broj dana veći od 0."
)

cijena_po_danu = st.number_input(
    "Cijena po danu (KM):",
    min_value=0.0,
    value=40.0,
    step=5.0,
    format="%.2f",
    help="Unesite cijenu u KM veću od 0."
)

if "zadnji_obracun" not in st.session_state:
    st.session_state.zadnji_obracun = None

if st.button("Izračunaj cijenu najma", type="primary"):
    if dani <= 0 or cijena_po_danu <= 0:
        st.session_state.zadnji_obracun = None
        st.error("Greška: Broj dana i cijena po danu moraju biti veći od 0!")
    else:
        osnovna_cijena = dani * cijena_po_danu
        if dani >= 3:
            popust = osnovna_cijena * 0.10
            ukupna_cijena = round(osnovna_cijena - popust, 2)
            poruka_detalji = f"Osnovna cijena: {osnovna_cijena:.2f} KM | Obračunat popust (10%): -{popust:.2f} KM"
        else:
            ukupna_cijena = round(osnovna_cijena, 2)
            poruka_detalji = "Popust od 10% se ne obračunava jer je najam kraći od 3 dana."

        st.session_state.zadnji_obracun = {
            "dani": int(dani),
            "cijena": float(cijena_po_danu),
            "ukupno": float(ukupna_cijena),
            "detalji": poruka_detalji
        }

if st.session_state.zadnji_obracun is not None:
    rez = st.session_state.zadnji_obracun
    st.success(f"Ukupna cijena za platiti: **{rez['ukupno']:.2f} KM**")
    st.info(rez["detalji"])

    if st.button("💾 Sačuvaj obračun u bazu"):
        try:
            db.table("obracuni").insert({
                "varijanta": "V03",
                "ulazi": {"dani": rez["dani"], "cijena": rez["cijena"]},
                "rezultati": {"ukupno": rez["ukupno"]}
            }).execute()
            st.success("Obračun je uspješno sačuvan u cloud bazu!")
            st.session_state.zadnji_obracun = None
        except Exception:
            st.error("Spremanje nije uspjelo. Provjerite konekciju s bazom.")

st.divider()

st.subheader("📋 Historija obračuna (zadnjih 20)")
try:
    odgovor = (
        db.table("obracuni")
        .select("*")
        .eq("varijanta", "V03")
        .order("created_at", desc=True)
        .limit(20)
        .execute()
    )
    zapisi = odgovor.data

    if zapisi:
        tabela_podaci = []
        for z in zapisi:
            tabela_podaci.append({
                "Vrijeme (UTC)": z["created_at"][:19].replace("T", " "),
                "Dani": z["ulazi"].get("dani"),
                "Cijena po danu (KM)": z["ulazi"].get("cijena"),
                "Ukupna cijena (KM)": z["rezultati"].get("ukupno")
            })
        st.dataframe(tabela_podaci, use_container_width=True)
    else:
        st.write("Još uvijek nema sačuvanih obračuna.")
except Exception:
    st.error("Historija trenutno nije dostupna.")

st.divider()
st.markdown("[Izvorni kod na GitHubu](https://github.com/m4id4/saas-v03-najam)")

