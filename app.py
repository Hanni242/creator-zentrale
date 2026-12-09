import os
import streamlit as st
import pandas as pd

from huggingface_hub import InferenceClient

client = InferenceClient(api_key=os.environ["HF_TOKEN"])

def frage_ki(nachrichten, max_tokens=100):
    antwort = client.chat_completion(
        model="Qwen/Qwen2.5-7B-Instruct",
        messages=nachrichten,
        max_tokens=max_tokens,
        temperature=0.1
    )
    return antwort.choices[0].message.content.strip()
    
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
        st.warning("🔒 Deal-Radar, Creator-Börse & Simm-Training sind im Basis-Paket gesperrt.")
        stimm_beispiele = "Freundlich und normal."
      
st.title("🚀 CreatorZentrale - Dein KI-Assistent")
st.write("Willkommen in deinem persönlichen Creator-Dashboard!")

tab1, tab2, tab3, tab4 = st.tabs(["🔥 Ideen-Tinder", "💬 Kommentar-Bot", "💰 Dealer-Radar", "📈 Creator-Börse"])

with tab1:
    st.header("🔥 Ideen-Tinder (Unendliche Swipe-Ideen)")

    if "gespeichert" not in st.session_state:
        st.session_state.gespeichert = []
    if "abgelehnt" not in st.session_state:
        st.session_state.abgelehnt = []
    if "aktuelle_idee" not in st.session_state:
        st.session_state.aktuelle_idee = "Tag im Leben eines Creators ohne Filter (vlog)"

    nische = st.text_input("Deine Nische / Dein Kanal-Thema:", "Lifestyle, Fashion & Alltag")

    def neue_ki_idee():
        vermeiden = ", ".join(st.session_state.abgelehnt) if st.session_state.abgelehnt else "nichts"
        prompt = [
            {"role": "system", "content": "Du bist ein kreativer Social-Media-Manager. Erfinde EINE kurze, virale Video-Idee (nur 1 Satz, maximal 15 Wörter) suf Deutsch."},
            {"role": "use", "content": f"Nische: {nische}. Erfinde eine neue Video-Idee. Vermeide unbedingt Themen wie: {vermeiden}."}
        ]
        return frage_ki(prompt)

    st.info(f"### 💡 {st.session_state.aktuelle_idee}")

    col1, col2 = st.columns(2)
    if col1.button("❌ Links wischen (Mag ich nicht)"):
        st.session_state.abgelehnt.append(st.session_state.aktuelle_idee)
        with st.spinner("KI lernt deinen Geschmack & erfindet neue Idee..."):
            st.session_state.aktuelle_idee = neue_ki_idee()
        st.rerun()

    if col2.button("♥️ Rechts wischen (In Dreh-Ordner)"):
        st.session_state.gespeichert.append(st.session_state.aktuelle_idee)
        with st.spinner("Gespeichert! KI erfindet die nächste Idee..."):
            st.session_state.aktuelle_idee = neue_ki_idee()
        st.rerun()

    st.subheader("📂 Dein Dreh-Ordner:")
    for item in st.session_state.gespeichert:
        st.write("✅", item)


with tab2:
    st.header("💬 Smart-Upload & KI-Kommentar-Bot")
    steckbrief = st.text_area(
        "Video-Steckbrief (Infos & Links für die KI):",
        "OUtfit: Schwarze Oversize Jacke von Zara (Link https://mein-shop.de)\nStandort: Cafe Central Berlin\nKamera: Sony ZV-E10"
    )
    test_frage = st.text_input("Simuliere einen Follower-Kommentar:", "Ey bro wie heißt die cam mit der du filmst?")
    if st.button("KI-Antwort generieren"):
        with st.spinner("Deine KI schreibt eine Antwort..."):
            nachrichten = [
                {"role": "system", "content": f"Du bist ein freundlicher Social-Media-Influencer. Beantworte den Kommentar kurz, locker auf Deutsch mit Emojis. Nutze NUR diese Infos: {steckbrief}. Nutze exakt diesen Schreibstil: {stimm_beispiele}"},
                {"role": "user", "content": test_frage}
            ]
            antwort = frage_ki(nachrichten, max_tokens=80)
            st.success(antwort)


with tab3:
    st.header("🛡️ KI Hate-Filter & Deal-Radar")
    if not ist_vip:
        st.error("🔒 Dieses Add-on ist nur im VIP-Paket (199 €/Monat) verfügbar. Wechsle links in der Seitenleiste auf VIP zu Testen!")
    else:
        neue_nachricht = st.text_input("Teste eine neue DM oder einen Kommentar:", "Hi, wir von Adidas planen eine Kooperation mit 5000 Euro Budget!")
 
        if st.button("Nachricht von KI prüfen lassen"):
            with st.spinner("KI analysiert die Nachricht..."):
                check_prompt = [
                    {
                        "role": "system",
                        "content": (
                            "Du ordnest Social-Media-Nachrichten streng in genau eine Kategorie ein:\n"
                            "- 'Hi wir wollen eine Kooperation / Sponsoring / Budgtet' -> WERBEDEAL\n"
                            "- 'Du bist dumm / Opfer / Krypto Geld verdienen / Klick auf mein Profil' -> HATE/SPAM\n"
                            "- 'Mega Video / Woher ist die Jacke?' -> FAN-KOMMENTAR\n"
                            "Antworte immer genau in diesem Format: KATEGORIE: [Wort] - [Kurze Begründung auf Deutsch]."
                        )   
                    },
                    {"role": "user", "content": f"Nachricht: {neue_nachricht}"}
                ]
                analyse = frage_ki(check_prompt, max_tokens=60)
                st.info(analyse)


with tab4:
    st.header("📈 Creator-Börse (Einnahmen-Chart)")
    if not ist_vip:
        st.error("🔒 Dieses Add-on ist nur im VIP-Paket (199 €/Monat) verfügbar. Wechsle links in der Seitenleiste auf VIP zum Testen!")
    else:
        daten = pd.DataFrame({
            "Einnahmen (€)": [120, 350, 310, 890, 1450, 2100, 1980]
        }, index=["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"])
        st.line_chart(daten)

