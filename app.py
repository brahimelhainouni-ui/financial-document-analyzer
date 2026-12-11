import pandas as pd
import streamlit as st

from metrics import load_financial_data

st.set_page_config(page_title="Finanzübersicht", layout="centered")
st.title("Finanzübersicht")

try:
    data = load_financial_data()
except (OSError, ValueError) as error:
    st.error(f"Die Finanzdaten konnten nicht geladen werden: {error}")
    st.stop()

latest = data.iloc[-1]
st.caption(f"Geschäftsjahr {int(latest['Year'])}")

def euro(value):
    return f"{value:,.0f}".replace(",", ".") + " €"

a, b, c = st.columns(3)
a.metric("Umsatz", euro(latest["Revenue"]))
b.metric("Gewinn", euro(latest["Net_Income"]))
margin = latest["Profit_Margin"]
c.metric("Gewinnmarge", f"{margin:.2f}".replace(".", ",") + " %" if pd.notna(margin) else "–")

st.subheader("Umsatz nach Jahr")
chart = data[["Year", "Revenue"]].rename(columns={"Year": "Jahr", "Revenue": "Umsatz (€)"})
chart["Jahr"] = chart["Jahr"].astype(str)
st.line_chart(chart, x="Jahr", y="Umsatz (€)", color="#444444")

st.subheader("Jahreszahlen")
table = data[["Year", "Revenue", "Net_Income", "Debt"]].copy()
table.columns = ["Jahr", "Umsatz", "Gewinn", "Schulden"]
for column in ["Umsatz", "Gewinn", "Schulden"]:
    table[column] = table[column].map(euro)
st.dataframe(table, hide_index=True)

if st.button("Finanzdaten mit Ollama analysieren"):
    try:
        from main import generate_ai_analysis

        with st.spinner("Ollama analysiert die Jahreszahlen …"):
            ergebnis = generate_ai_analysis(data)
        st.write(ergebnis)

    except Exception as fehler:
        st.error(f"Ollama: {fehler}")