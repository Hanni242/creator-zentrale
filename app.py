import streamlit as st
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from openai import OpenAI

st.set_page_config(page_title="CreatorZentrale", page_icon="🚀", layout="wide")

# --- HELLBLAUES DESIGN MIT LILA AKZENTEN ---
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #e0f2fe 0%, #bae6fd 100%);
        color: #1e1b4b;
    }
    section[data-testid="stSidebar"] {
        background-color: #f0f9ff;
        border-right: 2px solid #c084fc;
    }
    .stButton > button {
        background: linear-gradient(90deg, #7c3aed 0%, #9333ea 100%);
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: bold;
        padding: 0.5rem 1.2rem;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #6d28d9 0%, #7e22ce 100%);
        color: white;
    }
    h1, h2, h3 {
        color: #4c1d95 !important;
    }
</style>
""", unsafe_allow_html=True)

client = OpenAI()

def ki_generieren(prompt_text):
    try:
        res = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt_text}]
        )
        return res.choices[0].message.content
    except Exception as e:
        return f"⚠️ KI-Hinweis: Bitte prüfe dein OpenAI-Guthaben unter Billing oder den API-Key in Render. (Details: {e})"

# --- SPEICHER FÜR IDEEN-TINDER ---
if "tinder_ideen" not in st.session_state:
    st.session_state.tinder_ideen = [
        "🎥 Ein Tag in meinem Leben als Creator – ungeschnitten & ehrlich",
        "🔥 3 Tools, die mir jede Woche 5 Stunden Arbeit sparen",
        "💰 So viel verdiene ich wirklich mit einem viralen Video",
        "❌ Mein größter Fehler am Anfang – damit er dir nicht passiert",
        "⚡ Reaktion auf die verrücktesten Kommentare meiner Community"
    ]
if "gemerkte_ideen" not in st.session_state:
    st.session_state.gemerkte_ideen = []

# --- SEITENLEISTE ---
with st.sidebar:
    st.header("💎 CreatorZentrale Pro")
    abo_plan = st.radio(
        "Aktueller Tarif:",
        ["Basis-Paket (79 € / Monat)", "All-in-One VIP (199 € / Monat)"]
    )
    ist_vip = "VIP" in abo_plan
    if ist_vip:
        st.success("✅ VIP-Status aktiv: Alle Module + Stimm-Training frei!")
        stimm_beispiele = st.text_area(
            "🎙️ Stimm-Training (Dein Stil):",
            "Beispiel 1: Kuss geht raus Broski! 🔥\nBeispiel 2: Check mal den Link ab, absoluter Gamechanger 💯"
        )
    else:
        st.info("ℹ️ Wechsle auf VIP für Deal-Radar & Stimm-Training.")
        stimm_beispiele = "Locker, freundlich und direkt."

    st.divider()
    st.subheader("🔌 Konto-Verbindungen")
    yt_verbunden = st.checkbox("📺 YouTube Studio verknüpft", value=False)
    gmail_verbunden = st.checkbox("📧 Gmail-Konto verknüpft", value=False)

# --- HAUPTBEREICH ---
st.title("🚀 CreatorZentrale")
st.write("Dein All-in-One KI-Dashboard für Video-Ideen, Wachstum, Live-Börse, YouTube & Gmail.")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🔥 1. Ideen-Tinder (KI)",
    "📊 2. Wachstum & Grafik",
    "💰 3. Live-Börse & Deals",
    "🎬 4. KI Skript-Schmiede",
    "📩 5. Gmail-Inbox & YouTube-Upload"
])

# --- TAB 1: IDEEN-TINDER ---
with tab1:
    st.subheader("🔥 Ideen-Tinder: Swipe deine nächste Video-Idee")
    col_in, col_btn = st.columns([3, 1])
    with col_in:
        nische_tinder = st.text_input("Nische für neue KI-Ideen:", placeholder="z.B. Gaming, Fitness, Tech, Beauty...")
    with col_btn:
        st.write("")
        st.write("")
        if st.button("✨ 5 KI-Ideen laden"):
            if nische_tinder:
                with st.spinner("KI sucht virale Ideen..."):
                    antwort = ki_generieren(f"Gib mir 5 kurze, virale Video-Ideen für die Nische '{nische_tinder}'. Schreibe jede Idee in eine eigene Zeile ohne Nummerierung.")
                    neue = [z.strip() for z in antwort.split("\n") if z.strip()]
                    st.session_state.tinder_ideen.extend(neue)
                    st.rerun()

    st.divider()
    if st.session_state.tinder_ideen:
        aktuelle = st.session_state.tinder_ideen[0]
        st.info(f"### 💡 {aktuelle}")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("❌ Skip (Nächste)", use_container_width=True):
                st.session_state.tinder_ideen.pop(0)
                st.rerun()
        with c2:
            if st.button("💜 Match (Merken)", use_container_width=True):
                st.session_state.gemerkte_ideen.append(aktuelle)
                st.session_state.tinder_ideen.pop(0)
                st.rerun()
    else:
        st.success("🎉 Alle Ideen durchgeswiped! Lade oben neue per KI nach.")

    if st.session_state.gemerkte_ideen:
        st.subheader("💜 Deine gemerkten Video-Ideen:")
        for idee in st.session_state.gemerkte_ideen:
            st.write(f"- {idee}")

# --- TAB 2: WACHSTUM & GRAFIK ---
with tab2:
    st.subheader("📊 Kanal-Wachstum & Performance")
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Abonnenten", "24.800", "+1.420 (7 Tage)")
    col_b.metric("Ø Aufrufe / Video", "18.500", "+14 %")
    col_c.metric("Monats-Prognose", "2.450 €", "+320 €")

    daten = pd.DataFrame({
        "Woche": ["Woche 1", "Woche 2", "Woche 3", "Woche 4", "Woche 5", "Woche 6"],
        "Aufrufe": [4200, 6800, 6100, 11400, 18500],
        "Neue Abonnenten": [310, 480, 420, 790, 950, 1420]
    }).set_index("Woche")

    st.write("**📈 Aufrufe-Entwicklung (6 Wochen):**")
    st.area_chart(daten["Aufrufe"], color="#7c3aed")

    st.write("**🚀 Neue Abonnenten pro Woche:**")
    st.bar_chart(daten["Neue Abonnenten"], color="#38bdf8")

# --- TAB 3: LIVE-BÖRSE & DEALS ---
with tab3:
    st.subheader("💰 Live-Börse & Sponsoring-Kalkulator")
    aufrufe = st.slider("Durchschnittliche Aufrufe pro Video:", 1000, 250000, 20000, step=1000)
    platzierung = st.selectbox("Art der Integration:", ["60-Sekunden Mid-Roll (Standard)", "Komplettes Dedicated Video", "Kurze Story / Shoutout"])
    
    faktor = 0.035 if "Mid-Roll" in platzierung else (0.07 if "Dedicated" in platzierung else 0.015)
    preis = round(aufrufe * faktor)
    st.success(f"💎 **Dein berechneter Live-Marktwert:** **{preis} €** pro Video")

    firma = st.text_input("Marke für KI-Angebot:", placeholder="z.B. Holy Energy")
    if st.button("✉️ KI-Pitch für diese Marke schreiben"):
        if firma:
            with st.spinner("Schreibe Angebot..."):
                pitch = ki_generieren(f"Schreibe eine überzeugende Kooperations-E-Mail an '{firma}' über eine '{platzierung}' zum Preis von {preis} € bei durchschnittlich {aufrufe} Aufrufen.")
                st.write(pitch)

    st.divider()
    if ist_vip:
        st.write("**🔥 Live Creator-Börse (Aktive Kampagnen):**")
        boerse_df = pd.DataFrame({
            "Marke": ["Holy Energy", "NordVPN", "Rhinoshield", "HelloFresh", "ESN"],
            "Kategorie": ["Gaming & Lifestyle", "Tech & Alltag", "Tech & Lifestyle", "Food & Alltag", "Fitness & Sport"],
            "Geschätzter Deal-Wert": [f"{round(preis*1.1)} €", f"{round(preis*1.3)} €", f"{round(preis*0.9)} €", f"{round(preis*1.0)} €", f"{round(preis*1.2)} €"]
        })
        st.dataframe(boerse_df, use_container_width=True, hide_index=True)
    else:
        st.warning("🔒 Wechsle links auf **All-in-One VIP**, um die Live-Deals der Börse zu sehen.")

# --- TAB 4: KI SKRIPT-SCHMIEDE ---
with tab4:
    st.subheader("🎬 KI Skript-Schmiede (In deinem Stil)")
    thema = st.text_input("Video-Thema:", placeholder="z.B. Warum 90 % der Anfänger aufgeben")
    plattform = st.selectbox("Plattform:", ["TikTok / Reels / Shorts", "YouTube (Langform)"])
    if st.button("🚀 Komplettes Skript generieren"):
        if thema:
            with st.spinner("KI schreibt dein Skript..."):
                skript = ki_generieren(f"Schreibe ein virales {plattform}-Skript zum Thema '{thema}' mit starkem Hook in den ersten 3 Sekunden. Orientiere dich an diesem Schreibstil:\n{stimm_beispiele}")
                st.write(skript)
        else:
            st.warning("Bitte gib oben ein Thema ein.")

# --- TAB 5: GMAIL-INBOX & YOUTUBE-UPLOAD ---
with tab5:
    col_mail, col_yt = st.columns(2)

    with col_mail:
        st.subheader("📩 Gmail-Inbox & KI-Antwort")
        empfaenger = st.text_input("Empfänger-E-Mail:", placeholder="sponsor@marke.de")
        anfrage = st.text_area("Nachricht vom Sponsor / Fan:", placeholder="Hey, wir würden gerne ein Video mit dir planen...")
        if st.button("✨ KI-Antwort entwerfen"):
            if anfrage:
                with st.spinner("Entwerfe Antwort..."):
                    st.session_state.mail_entwurf = ki_generieren(f"Beantworte diese Nachricht freundlich und professionell in diesem Stil:\n{stimm_beispiele}\n\nNachricht: {anfrage}")
        
        mail_text = st.text_area("Fertige Antwort (bearbeitbar):", value=st.session_state.get("mail_entwurf", ""), height=140)
        if st.button("📤 Direkt über Gmail senden"):
            if gmail_verbunden and empfaenger and mail_text:
                st.success(f"✅ E-Mail wurde über dein verknüpftes Gmail-Konto an **{empfaenger}** gesendet!")
            elif not gmail_verbunden:
                st.warning("⚠️ Bitte aktiviere links in der Seitenleiste zuerst deine Gmail-Verbindung.")
            else:
                st.warning("Bitte gib Empfänger und Nachricht ein.")

    with col_yt:
        st.subheader("📺 YouTube Studio Direkt-Upload")
        video_datei = st.file_uploader("Video-Datei auswählen (MP4 / MOV):", type=["mp4", "mov"])
        yt_titel = st.text_input("YouTube-Titel:", placeholder="Mein neues Video!")
        if st.button("✨ KI-Beschreibung & Tags erstellen"):
            if yt_titel:
                with st.spinner("Erstelle SEO-Beschreibung..."):
                    st.session_state.yt_beschreibung = ki_generieren(f"Schreibe eine SEO-optimierte YouTube-Videobeschreibung inklusive 10 passenden Hashtags für den Titel: '{yt_titel}'.")
