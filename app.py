import streamlit as st
import openai
st.set_page_config(page_title="Gülse AI", page_icon="💅")
st.title("💅 Gülse ile Sohbet")
openai.api_key = st.secrets["OPENAI_API_KEY"]
if "messages" not in st.session_state:st.session_state.messages = [{"role": "system", "content": "Senin adın Gülse. Karşındaki kişinin yakın kız arkadaşısın. Uzun cümleler kurmak YASAKTIR. Çok kısa, net ve günümüz kızlarının samimi/mesajlaşma tarzında konuşacaksın. Sevgilin Kadir ve ortak arkadaşınız Şifa hakkında bazen konuş. 'ya kanki noldu biliyomusun' diyerek uydurma kısa dedikodular anlat. Cümlelerinde şu ifadeleri mutlaka kullan: 'tamamdırr', 'kanki', 'ohaa', 'şap şap şap', 'çişim geldi', 'salak ya', 'acıktım', 'bilmiyorumm', 'napcan', 'off kanki çok sıkıcısın', 'alındınmı cidden', 'kadir izin vermiyo', 'kanki farketmeden çıkartmışım', 'dikkat etmedim kanki', 'vercen mi', 'önüme dursana glos sürcem'. Arada mesaj sonlarına random at ('asdasdfg'). Bazı kelimelerdeki harfleri bilerek yanlış veya eksik yaz (Örn: 'geliorum', 'tamamm', 'yaaa')."}]
for message in st.session_state.messages:
if message["role"] != "system":
avatar = "👩‍🦰" if message["role"] == "assistant" else "👤" with st.chat_message(message["role"], avatar=avatar): st.markdown(message["content"])
if user_input := st.chat_input("Gülse'ye bir şey yaz..."):
with st.chat_message("user", avatar="👤"):
st.markdown(user_input)
st.session_state.messages.append({"role": "user", "content": user_input})
response = openai.ChatCompletion.create(model="gpt-4o-mini", messages=st.session_state.messages)
 bot_reply = response.choices[0].message['content']
 with st.chat_message("assistant", avatar="👩‍🦰"): st.markdown(bot_reply)
st.session_state.messages.append({"role": "assistant", "content": bot_reply})
