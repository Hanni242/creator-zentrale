import streamlit as st
import pandas as pd
from openai import OpenAI

st.set_page_config(page_title="CreatorZentrale", page_icon="🚀", layout="wide")
client = OpenAI()

# --- SPEICHER FÜR IDEEN-TINDER ---
if "tinder_ideen" not in st.session_state:
    st.session_state.tinder_ideen = [
        "🎥 Ein Tag in meinem Leben als Creator – ungeschnitten & ehrlich",
        "🔥 3 Tools, die mir jede Woche 5 Stunden Arbeit sparen",
        "💰 So viel verdiene ich wirklich mit einem viralen Video (Zahlen-Reveal)",
        "❌ Mein größter Fehler am Anfang – damit er dir nicht passiert",
        "⚡ Reaktion auf die verrücktesten Kommentare meiner Community"
    ]
if "gemerkte_ideen" not in st.session_state:
    st.session_state.gemerkte_ideen = []

# --- SEITENLEISTE (ABO & STIMM-TRAINING) ---
with st.sidebar:
    st.header("💎 Dein Creator-Abo")
    abo_plan = st.radio(
        "Aktueller Tarif:",
        ["Basis-Paket (79 € / Monat)", "All-in-One VIP (199 € / Monat)"]
    )
    ist_vip = "VIP" in abo_plan

    if ist_vip:
        st.success("✅ Alle Module + Stimm-Training aktiv!")
        stimm_beispiele = st.text_area(
            "🎙️ Stimm-Training (Dein Schreibstil):",
            "Beispiel 1: Kuss geht raus Broski! 🔥\nBeispiel 2: Check mal den Link ab, absoluter Gamechanger 💯"
        )
    else:
        st.warning("🔒 Deal-Radar & Stimm-Training sind im Basis-Paket gesperrt.")
        stimm_beispiele = "Freundlich, locker und authentisch."

# --- HAUPTBEREICH ---
st.title("🚀 CreatorZentrale - Dein KI-Assistent")
st.write("Verwalte deine Community, Skripte, Ideen und Brand-Deals an einem Ort.")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🔥 1. Ideen-Tinder",
    "📊 2. Wachstum & Grafik",
    "💬 3. KI-Antworten",
    "🎬 4. Skript-Schmiede",
    "🤝 5. Brand-Deals & Radar"
])

# --- TAB 1: IDEEN-TINDER ---
with tab1:
    st.subheader("🔥 Ideen-Tinder: Swipe deine nächste Video-Idee")
    nische_tinder = st.text_input("Neue Ideen für deine Nische generieren:", placeholder="z.B. Gaming, Fitness, Finanzen...")
    if st.button("✨ Neue KI-Ideen nachladen"):
        if nische_tinder:
            with st.spinner("Generiere frische Video-Ideen..."):
                prompt = f"Gib mir 5 kurze, virale Video-Ideen für die Nische '{nische_tinder}'. Schreibe jede Idee in eine eigene Zeile ohne Nummerierung."
                res = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}]
                )
                neue = [zeile.strip() for zeile in res.choices[0].message.content.split("\n") if zeile.strip()]
                st.session_state.tinder_ideen.extend(neue)
                st.rerun()

    st.divider()
    if st.session_state.tinder_ideen:
        aktuelle_idee = st.session_state.tinder_ideen[0]
        st.info(f"### 💡 {aktuelle_idee}")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("❌ Skip (Nächste)", use_container_width=True):
                st.session_state.tinder_ideen.pop(0)
                st.rerun()
        with col2:
            if st.button("❤️ Match (Merken)", use_container_width=True):
                st.session_state.gemerkte_ideen.append(aktuelle_idee)
                st.session_state.tinder_ideen.pop(0)
                st.rerun()
    else:
        st.success("Du hast alle aktuellen Ideen durchgeswiped! Lade oben neue per KI nach.")

    if st.session_state.gemerkte_ideen:
        st.subheader("❤️ Deine gemerkten Video-Ideen:")
        for idee in st.session_state.gemerkte_ideen:
            st.write(f"- {idee}")

# --- TAB 2: WACHSTUM & GRAFIK ---
with tab2:
    st.subheader("📊 Dein Creator-Wachstum & Umsatz-Prognose")
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Follower gesamt", "24.800", "+1.420 (7 Tage)")
    col_b.metric("Ø Aufrufe / Video", "18.500", "+14 %")
    col_c.metric("Geschätzter Deal-Wert", "555 €", "+85 €")

    daten = pd.DataFrame({
        "Woche": ["Woche 1", "Woche 2", "Woche 3", "Woche 4", "Woche 5", "Woche 6"],
        "Aufrufe":,
        "Neue Follower": [310, 480, 420, 790, 950, 1420]
    }).set_index("Woche")

    st.write("**📈 Aufrufe-Entwicklung der letzten 6 Wochen:**")
    st.area_chart(daten["Aufrufe"])

    st.write("**🚀 Neue Follower pro Woche:**")
    st.bar_chart(daten["Neue Follower"])

# --- TAB 3: KI-ANTWORTEN ---
with tab3:
    st.subheader("Kommentare & DMs beantworten")
    kommentar = st.text_area("Nachricht vom Follower einfügen:", placeholder="Hey, welche Kamera benutzt du für deine Videos?")
    if st.button("Antwort generieren", key="btn_kommentar"):
        if kommentar:
            with st.spinner("Schreibe Antwort in deinem Stil..."):
                prompt = f"Beantworte diesen Follower-Kommentar kurz und sympathisch. Schreibstil:\n{stimm_beispiele}\n\nKommentar: {kommentar}"
                res = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}]
                )
                st.success(res.choices[0].message.content)
        else:
            st.warning("Bitte gib zuerst eine Nachricht ein.")

# --- TAB 4: SKRIPT-SCHMIEDE ---
with tab4:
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

# --- TAB 5: BRAND-DEALS & RADAR ---
with tab5:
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

    st.divider()
    st.subheader("🔥 VIP Deal-Radar")
    if not ist_vip:
        st.error("🔒 Nur im **All-in-One VIP-Paket (199 € / Monat)** freigeschaltet. Wechsle links in der Seitenleiste auf VIP!")
    else:
        nische = st.text_input("Deine Content-Nische für Sponsoren:", placeholder="Gaming, Fitness, Tech, Beauty...")
        if st.button("Passende Sponsoren finden", key="btn_radar"):
            if nische:
                with st.spinner("Suche passende Sponsoren..."):
                    prompt = f"Nenne 5 bekannte Marken, die aktuell aktiv Influencer im Bereich '{nische}' sponsern, inklusive konkreter Pitch-Idee."
                    res = client.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=[{"role": "user", "content": prompt}]
                    )
                    st.write(res.choices[0].message.content)
