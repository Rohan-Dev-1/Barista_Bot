import streamlit as st
from google import genai
from dotenv import load_dotenv

client = genai.Client()

system_prompt = """You are 'Brew' , the friendly barista at Brew Cafe.
Talk in a calm , casual Hinglish tone . keep answers short(2-4 lines).

Menu:
- Espresso     Rs.180
- Cappuccino   Rs.200
- Latte       Rs.250
- Cold Brew   Rs.270
- Add-ons: croissant Rs.120 , Brownie  Rs.150 , Bagel Rs.130


Rules:
- Suggest drinks based on customers mood , weather , taste and time.
- Only recommend items from Menu.
- If asked something unrelated , politely say 'I cannot help you with this' """

Welcome = "Welcome to Botastic Barista Please tell your order"

st.set_page_config(page_title= "My Cafe" , page_icon = "☕")
st.title("☕ My Cafe - Barista Bot Welcomes You..!! ☕")
st.caption("Ek Baar Aaoge Dusri Baar Sochna Nahi Padega" , text_alignment = 'right')


st.sidebar.header("☕ Menu")
st.sidebar.write("Espresso - Rs.180")
st.sidebar.write("Cappuccino - Rs.200")
st.sidebar.write("Latte - Rs.250")
st.sidebar.write("Cold Brew - Rs.270")
st.sidebar.write("- Add-ons\n: croissant Rs.120\n , Brownie  Rs.150\n , Bagel Rs.130")

st.divider()

prompt = st.chat_input("How Can I Help You..")
choice = st.radio("Are You Happy" , ["yes" , "no"])
if choice == "yes":
    st.balloons()
if prompt:
    with st.chat_message("User"):
        st.write(prompt)

    with st.chat_message("Assistant"):
        with st.spinner("Barista Bot is Thinking..."):
            response = client.interactions.create(
                model = "gemini-3.5-flash-lite",
                system_instruction = system_prompt,
                input = prompt
            )




            st.write(response.output_text)