import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="CreatorZentrale", page_icon="🚀", layout="wide")

# API-Key sicher aus den Render-Umgebungsvariablen laden
client = OpenAI()

# --- SEITENLEISTE (ABO & STIMM-TRAINING) ---
with st.sidebar:
    st.header("💎 Dein Creator-Abo")
    abo_plan = st.radio(
        "Aktueller Tarif:",
        ["Basis-Paket (79 € / Monat)", "All-in-One VIP (199 € / Monat)"]
    )
    ist_vip = "VIP" in abo_plan

    if ist_vip:
        st.success("✅ Alle 5 Module + Stimm-Training aktiv!")
        stimm_beispiele = st.text_area(
            "🎙️ Stimm-Training (Dein Schreibstil):",
            "Beispiel 1: Kuss geht raus Broski! 🔥\nBeispiel 2: Check mal den Link ab, absoluter Gamechanger 💯"
        )
    else:
        st.warning("🔒 Deal-Radar, Creator-Börse & Stimm-Training sind im Basis-Paket gesperrt.")
        stimm_beispiele = "Freundlich, locker und authentisch."

# --- HAUPTBEREICH ---
st.title("🚀 CreatorZentrale - Dein KI-Assistent")
st.write("Verwalte deine Community, Skripte und Brand-Deals an einem Ort.")

tab1, tab2, tab3, tab4 = st.tabs([
    "💬 1. KI-Antworten",
    "🎬 2. Skript-Schmiede",
    "🤝 3. Brand-Deals & Media Kit",
    "🔥 4. Deal-Radar & Börse (VIP)"
])

# --- TAB 1: KI-ANTWORTEN ---
with tab1:
    st.subheader("Kommentare & DMs beantworten")
    kommentar = st.text_area("Nachricht vom Follower einfügen:", placeholder="Hey, welche Kamera benutzt du für deine Videos?")
    if st.button("Antwort generieren", key="btn_kommentar"):
        if kommentar:
            with st.spinner("Schreibe Antwort in deinem Stil..."):
                prompt = f"Beantworte diesen Follower-Kommentar kurz und sympathisch. Orientiere dich an diesem Schreibstil:\n{stimm_beispiele}\n\nKommentar: {kommentar}"
                res = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}]
                )
                st.success(res.choices[0].message.content)
        else:
            st.warning("Bitte gib zuerst eine Nachricht ein.")

# --- TAB 2: SKRIPT-SCHMIEDE ---
with tab2:
    st.subheader("Virale Video-Skripte erstellen")
    thema = st.text_input("Video-Thema:", placeholder="3 Fehler beim Start als Content Creator")
    plattform = st.selectbox("Plattform:", ["TikTok / Reels / Shorts", "YouTube (Langform)"])
    if st.button("Skript schreiben", key="btn_skript"):
        if thema:
            with st.spinner("Erstelle dein Skript..."):
                prompt = f"Schreibe ein packendes {plattform}-Skript zum Thema '{thema}' inklusive starkem Hook in den ersten 3 Sekunden. Schreibstil:\n{stimm_beispiele}"
                res = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}]
                )
                st.write(res.choices[0].message.content)
        else:
            st.warning("Bitte gib ein Thema ein.")

# --- TAB 3: BRAND-DEALS & MEDIA KIT ---
with tab3:
    st.subheader("Sponsoring-Anfragen & Preisrechner")
    firma = st.text_input("Marke / Unternehmen:", placeholder="z.B. Holy Energy")
    aufrufe = st.number_input("Durchschnittliche Aufrufe pro Video:", min_value=100, value=10000, step=500)
    if st.button("Pitch & Preisvorschlag erstellen", key="btn_deal"):
        if firma:
            empfohlener_preis = round(aufrufe * 0.03)
            st.info(f"💰 **Empfohlener Richtpreis:** ca. **{empfohlener_preis} €** pro Integration")
            with st.spinner("Erstelle professionelle Antwort-Mail..."):
                prompt = f"Schreibe eine professionelle, selbstbewusste Kooperations-Antwort an '{firma}' mit einem Preisvorschlag von {empfohlener_preis} € bei durchschnittlich {aufrufe} Aufrufen."
                res = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}]
                )
                st.write(res.choices[0].message.content)
        else:
            st.warning("Bitte gib den Namen der Marke ein.")

# --- TAB 4: DEAL-RADAR & BÖRSE (VIP) ---
with tab4:
    if not ist_vip:
        st.error("🔒 Dieses Modul ist nur im **All-in-One VIP-Paket (199 € / Monat)** freigeschaltet.")
        st.write("Wechsle links in der Seitenleiste auf den **All-in-One VIP-Tarif**, um das Deal-Radar sofort zu testen!")
    else:
        st.subheader("🔥 Aktuelles Deal-Radar & Sponsoren-Suche")
        nische = st.text_input("Deine Content-Nische:", placeholder="Gaming, Fitness, Tech, Beauty...")
        if st.button("Passende Sponsoren finden", key="btn_radar"):
            if nische:
                with st.spinner("Analysiere aktive Sponsoren in deiner Nische..."):
                    prompt = f"Nenne 5 bekannte Marken, die aktuell aktiv Influencer im Bereich '{nische}' sponsern, inklusive konkreter Pitch-Idee für jede Marke."
                    res = client.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=[{"role": "user", "content": prompt}]
                    )
                    st.write(res.choices[0].message.content)
            else:
                st.warning("Bitte gib deine Nische ein.")
