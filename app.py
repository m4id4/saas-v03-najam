import streamlit as st

st.set_page_config(page_title="V03 - Najam opreme", page_icon="🛠️")

st.title("Najam opreme")
st.subheader("Šifra varijante: V03")
st.write("Unesite podatke za obračun cijene najma. Za 3 ili više dana ostvarujete 10% popusta.")

# Polja za unos sa jedinicama mjere
dani = st.number_input("Broj dana najma (dani):", min_value=0, step=1, value=3)
cijena_po_danu = st.number_input("Cijena po danu (KM):", min_value=0.0, step=1.0, value=40.0, format="%.2f")

# Provjera nevažećeg unosa i obračun
if st.button("Izračunaj cijenu"):
    if dani <= 0 or cijena_po_danu <= 0:
        st.error("Greška: Broj dana i cijena po danu moraju biti veći od 0.")
    else:
        osnovna_cijena = dani * cijena_po_danu
        if dani >= 3:
            popust = osnovna_cijena * 0.10
            ukupno = osnovna_cijena - popust
            st.success(f"Ukupna cijena najma: **{ukupno:.2f} KM** (ostvaren popust od 10%, odnosno {popust:.2f} KM).")
        else:
            ukupno = osnovna_cijena
            st.success(f"Ukupna cijena najma: **{ukupno:.2f} KM** (bez popusta).")

st.divider()
st.markdown("[Izvorni kod na GitHubu](https://github.com/m4id4/saas-v03-najam)")

