import streamlit as st
import pandas as pd
from openai import OpenAI

st.set_page_config(page_title="CreatorZentrale", layout="wide")

# --- EDLES PASTELL-DESIGN (EISBLAU & SANFTES LAVENDEL) ---
st.markdown("""
<style>
    @import url('https://googleapis.com');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .stApp {
        background: linear-gradient(160deg, #f4f9ff 0%, #eef5ff 55%, #f5f2ff 100%);
        color: #1e293b;
    }

    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }

    /* Pastell-Lila & Eisblau Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #c4b5fd 0%, #a78bfa 100%);
        color: #1e1b4b;
        border: 1px solid #ddd6fe;
        border-radius: 12px;
        font-weight: 600;
        padding: 0.55rem 1.3rem;
        box-shadow: 0 2px 8px rgba(167, 139, 250, 0.22);
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #b8a5fc 0%, #9676f8 100%);
        color: #1e1b4b;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(167, 139, 250, 0.32);
    }

    /* Karten & Eingabefelder */
    div[data-testid="stMetric"], div[data-testid="stExpander"] {
        background-color: rgba(255, 255, 255, 0.85);
        border: 1px solid #e0ecff;
        border-radius: 14px;
        padding: 14px;
        box-shadow: 0 2px 10px rgba(148, 163, 184, 0.08);
    }

    .stTextInput > div > div > input, .stTextArea textarea, .stSelectbox > div > div {
        background-color: #ffffff !important;
        border: 1px solid #dbeafe !important;
        border-radius: 10px !important;
        color: #1e293b !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(255, 255, 255, 0.6);
        padding: 6px;
        border-radius: 14px;
        border: 1px solid #e0ecff;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 8px 16px;
        font-weight: 500;
        color: #475569;
    }

    .stTabs [aria-selected="true"] {
        background-color: #ede9fe !important;
        color: #4c1d95 !important;
        font-weight: 600;
    }

    h1 {
        color: #1e293b !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em;
    }

    h2, h3 {
        color: #334155 !important;
        font-weight: 600 !important;
    }
</style>
""", unsafe_allow_html=True)

client = OpenAI()

def ki_generieren(prompt_text):
    try:
        res = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "Du schreibst natürlich, modern und authentisch wie ein echter Social-Media-Strategist. Vermeide übertriebene Emojis, Floskeln oder roboterhafte Einleitungen."
                },
                {"role": "user", "content": prompt_text}
            ]
        )
        return res.choices[0].message.content
    except Exception as e:
        return f"Hinweis: Bitte prüfe dein OpenAI-Guthaben oder den API-Key in Render. ({e})"

# --- SPEICHER FÜR IDEEN-TINDER ---
if "tinder_ideen" not in st.session_state:
    st.session_state.tinder_ideen = [
        "Ein ehrlicher Tag hinter den Kulissen meines Creator-Alltags",
        "Drei Workflows, die mir jede Woche fünf Stunden Produktion sparen",
        "Transparente Zahlen: Was ein virales Video wirklich einbringt",
        "Mein größter Fehler im ersten Jahr – und wie du ihn vermeidest",
        "Reaktion auf die spannendsten Fragen aus meiner Community"
    ]
if "gemerkte_ideen" not in st.session_state:
    st.session_state.gemerkte_ideen = []

# --- SEITENLEISTE ---
with st.sidebar:
    st.markdown("### CreatorZentrale")
    st.caption("Workspace & Mitgliedschaft")
    abo_plan = st.radio(
        "Aktiver Tarif",
        ["Basis (79 € / Monat)", "All-in-One VIP (199 € / Monat)"]
    )
    ist_vip = "VIP" in abo_plan
    if ist_vip:
        st.success("VIP-Zugang aktiv: Alle Werkzeuge & Stimmprofil freigeschaltet.")
        stimm_beispiele = st.text_area(
            "Persönliches Stimmprofil",
            "Locker, direkt, auf Augenhöhe, ohne unnötige Füllwörter."
        )
    else:
        st.info("Im VIP-Tarif sind zusätzlich Live-Börse und Stimmprofil enthalten.")
        stimm_beispiele = "Natürlich, freundlich und klar."

    st.divider()
    st.markdown("**Integrationen**")
    yt_verbunden = st.checkbox("YouTube Studio verbunden", value=False)
    gmail_verbunden = st.checkbox("Gmail-Postfach verbunden", value=False)

# --- HAUPTBEREICH ---
st.title("CreatorZentrale")
st.caption("Redaktionsplan, Kanal-Analyse, Sponsoring-Kalkulator und Kommunikation an einem Ort.")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Ideen-Tinder",
    "Wachstum & Analytics",
    "Börse & Kalkulator",
    "Skript-Studio",
    "Inbox & Upload"
])

# --- TAB 1: IDEEN-TINDER ---
with tab1:
    st.subheader("Ideen-Tinder")
    col_in, col_btn = st.columns([3, 1])
    with col_in:
        nische_tinder = st.text_input("Nische oder Thema für neue Vorschläge", placeholder="z.B. Tech, Fitness, Design, Finanzen")
    with col_btn:
        st.write("")
        st.write("")
        if st.button("Neue Ideen laden", use_container_width=True):
            if nische_tinder:
                with st.spinner("Suche passende Formate..."):
                    antwort = ki_generieren(f"Nenne 5 starke, konkrete Video-Ideen für die Nische '{nische_tinder}'. Schreibe jede Idee in eine eigene Zeile ohne Nummerierung und ohne Emojis.")
                    neue = [z.strip() for z in antwort.split("\n") if z.strip()]
                    st.session_state.tinder_ideen.extend(neue)
                    st.rerun()

    st.divider()
    if st.session_state.tinder_ideen:
        aktuelle = st.session_state.tinder_ideen[0]
        st.markdown(f"""
        <div style="background-color: #ffffff; border: 1px solid #ddd6fe; border-radius: 16px; padding: 28px; margin-bottom: 16px; box-shadow: 0 4px 14px rgba(167, 139, 250, 0.12);">
            <span style="font-size: 12px; text-transform: uppercase; letter-spacing: 0.08em; color: #7c3aed; font-weight: 600;">Aktueller Vorschlag</span>
            <h3 style="margin-top: 8px; margin-bottom: 0; color: #1e293b;">{aktuelle}</h3>
        </div>
        """, unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            if st.button("Überspringen", use_container_width=True):
                st.session_state.tinder_ideen.pop(0)
                st.rerun()
        with c2:
            if st.button("Merken", use_container_width=True):
                st.session_state.gemerkte_ideen.append(aktuelle)
                st.session_state.tinder_ideen.pop(0)
                st.rerun()
    else:
        st.success("Alle aktuellen Vorschläge wurden durchgesehen. Lade oben neue Ideen nach.")

    if st.session_state.gemerkte_ideen:
        st.markdown("#### Merkliste")
        for idee in st.session_state.gemerkte_ideen:
            st.write(f"• {idee}")

# --- TAB 2: WACHSTUM & ANALYTICS ---
with tab2:
    st.subheader("Kanal-Wachstum & Performance")
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Abonnenten", "24.800", "+1.420 (7 Tage)")
    col_b.metric("Ø Aufrufe / Video", "18.500", "+14 %")
    col_c.metric("Monats-Prognose", "2.450 €", "+320 €")

    st.write("")
    daten = pd.DataFrame({
        "Woche": ["Woche 1", "Woche 2", "Woche 3", "Woche 4", "Woche 5", "Woche 6"],
        "Aufrufe": [4200, 6800, 6100, 11400, 14900, 18500]
        "Neue Abonnenten": [310, 480, 420, 790, 950, 1420]
    }).set_index("Woche")

    st.markdown("**Aufrufe-Entwicklung (6 Wochen)**")
    st.area_chart(daten["Aufrufe"], color="#a78bfa")

    st.markdown("**Neue Abonnenten pro Woche**")
    st.bar_chart(daten["Neue Abonnenten"], color="#93c5fd")

# --- TAB 3: BÖRSE & KALKULATOR ---
with tab3:
    st.subheader("Sponsoring-Kalkulator & Live-Börse")
    aufrufe = st.slider("Durchschnittliche Aufrufe pro Video", 1000, 250000, 20000, step=1000)
    platzierung = st.selectbox("Format der Integration", ["60-Sekunden Mid-Roll", "Dedicated Video", "Story / Kurz-Integration"])

    faktor = 0.035 if "Mid-Roll" in platzierung else (0.07 if "Dedicated" in platzierung else 0.015)
    preis = round(aufrufe * faktor)
    st.info(f"Empfohlener Richtpreis: **{preis} €** pro Integration")

    firma = st.text_input("Marke für Angebots-Entwurf", placeholder="z.B. Holy Energy")
    if st.button("Angebot formulieren"):
        if firma:
            with st.spinner("Erstelle Entwurf..."):
                pitch = ki_generieren(f"Formuliere eine professionelle, selbstbewusste Kooperations-E-Mail an '{firma}' über ein '{platzierung}' zum Preis von {preis} € bei durchschnittlich {aufrufe} Aufrufen. Ohne Emojis.")
                st.write(pitch)

    st.divider()
    if ist_vip:
        st.markdown("**Aktive Kampagnen in der Creator-Börse**")
        boerse_df = pd.DataFrame({
            "Marke": ["Holy Energy", "NordVPN", "Rhinoshield", "HelloFresh", "ESN"],
            "Branche": ["Gaming & Lifestyle", "Tech & Alltag", "Tech & Lifestyle", "Food & Alltag", "Fitness & Sport"],
            "Kalkulierter Wert": [f"{round(preis*1.1)} €", f"{round(preis*1.3)} €", f"{round(preis*0.9)} €", f"{round(preis*1.0)} €", f"{round(preis*1.2)} €"]
        })
        st.dataframe(boerse_df, use_container_width=True, hide_index=True)
    else:
        st.warning("Wechsle links auf All-in-One VIP, um die aktuellen Kampagnen der Börse einzusehen.")

# --- TAB 4: SKRIPT-STUDIO ---
with tab4:
    st.subheader("Skript-Studio")
    thema = st.text_input("Video-Thema", placeholder="z.B. Warum 90 % der Creator im ersten Jahr aufhören")
    plattform = st.selectbox("Plattform", ["TikTok / Reels / Shorts", "YouTube (Langform)"])
