import streamlit as st

st.set_page_config(page_title="Gestion Linge Hôtel", layout="centered")

st.title("📦 Gestion linge - Hôtel")

# =========================
# 📊 PRÉVISIONNEL
# =========================
st.header("📊 Prévisionnel")

prev_recouche = st.number_input("Recouche prévue", min_value=0, step=1)
prev_depart = st.number_input("Départ prévu", min_value=0, step=1)
prev_twin = st.number_input("Twin prévu", min_value=0, step=1)

# =========================
# 📈 RÉEL
# =========================
st.header("📈 Réel")

real_recouche = st.number_input("Recouche réel", min_value=0, step=1)
real_depart = st.number_input("Départ réel", min_value=0, step=1)
real_twin = st.number_input("Twin réel", min_value=0, step=1)

# =========================
# ♻️ REBUT
# =========================
st.header("♻️ Rebut")

rebut_petite = st.number_input("Petite serviette", min_value=0, step=1)
rebut_grande = st.number_input("Grande serviette", min_value=0, step=1)
rebut_piscine = st.number_input("Piscine", min_value=0, step=1)
rebut_tapis = st.number_input("Tapis bain", min_value=0, step=1)
rebut_oreiller = st.number_input("Tête oreiller", min_value=0, step=1)

# =========================
# 📦 STOCK
# =========================
st.header("📦 Stock")

stock_reel = st.number_input("Stock réel", min_value=0, step=1)
stock_previsionnel = st.number_input("Stock prévisionnel", min_value=0, step=1)
max_linge = st.number_input("Max lingerie", min_value=0, step=1)

# =========================
# 🔘 CALCULS
# =========================
if st.button("Calculer"):

    prev_total = prev_recouche + prev_depart + prev_twin
    real_total = real_recouche + real_depart + real_twin

    rebut_total = (
        rebut_petite +
        rebut_grande +
        rebut_piscine +
        rebut_tapis +
        rebut_oreiller
    )

    stock_theorique = stock_reel + prev_total - real_total - rebut_total

    ecart_stock = stock_theorique - max_linge

    st.divider()
    st.subheader("📊 Résultats")

    st.write(f"Prévisionnel total : {prev_total}")
    st.write(f"Réel total : {real_total}")
    st.write(f"Rebut total : {rebut_total}")

    st.write(f"Stock théorique : {stock_theorique}")
    st.write(f"Écart max lingerie : {ecart_stock}")

    st.divider()

    # ALERTES
    if stock_theorique < 0:
        st.error("Stock incohérent")
    elif stock_theorique > max_linge:
        st.warning("Dépassement stock max")
    else:
        st.success("OK")
