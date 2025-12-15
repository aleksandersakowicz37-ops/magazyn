import streamlit as st

# Inicjalizacja listy w sesji
if "magazyn" not in st.session_state:
    st.session_state.magazyn = []

st.title("📦 Prosty magazyn")

# Dodawanie towaru
st.header("Dodaj towar")
nowy_towar = st.text_input("Nazwa towaru")

if st.button("Dodaj"):
    if nowy_towar:
        st.session_state.magazyn.append(nowy_towar)
        st.success(f"Dodano towar: {nowy_towar}")
    else:
        st.warning("Podaj nazwę towaru")

# Usuwanie towaru
st.header("Usuń towar")
if st.session_state.magazyn:
    towar_do_usuniecia = st.selectbox(
        "Wybierz towar do usunięcia",
        st.session_state.magazyn
    )

    if st.button("Usuń"):
        st.session_state.magazyn.remove(towar_do_usuniecia)
        st.success(f"Usunięto towar: {towar_do_usuniecia}")
else:
    st.info("Magazyn jest pusty")

# Wyświetlanie magazynu
st.header("📋 Stan magazynu")
st.write(st.session_state.magazyn)
