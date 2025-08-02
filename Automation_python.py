import streamlit as st
import pywhatkit
import smtplib

st.title("📌 Automation Panel - Streamlit")

task = st.selectbox("Choose Task", ["Send WhatsApp", "Send Email"])

if task == "Send WhatsApp":
    phone = st.text_input("Enter Phone Number (+91...)")
    message = st.text_area("Enter Message")
    hour = st.number_input("Hour", min_value=0, max_value=23, step=1)
    minute = st.number_input("Minute", min_value=0, max_value=59, step=1)
    
    if st.button("Send"):
        pywhatkit.sendwhatmsg(phone, message, hour, minute)
        st.success("WhatsApp message scheduled.")

elif task == "Send Email":
    sender = st.text_input("Sender Email")
    password = st.text_input("App Password", type='password')
    receiver = st.text_input("Receiver Email")
    message = st.text_area("Email Message")
    
    if st.button("Send Email"):
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, message)
        st.success("Email Sent Successfully.")
