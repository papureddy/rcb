import streamlit as st
from PIL import Image
from pymongo import MongoClient
from datetime import datetime
import re

# --- Streamlit Config ---
st.set_page_config(page_title="Donate to Nature 🌱", layout="centered")

# --- MongoDB Setup ---
MONGO_URI = "mongodb+srv://dummy:1234@cluster0.6wr4bga.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(MONGO_URI)
db = client["CarbonApp"]
donation_col = db["donations"]
feedback_col = db["feedback"]

# --- Page Header ---
st.markdown("## 🌱  Tree Plantation Initiative")
st.markdown("""
We are committed to environmental responsibility and sustainability.

**Our goal is to plant trees and increase green cover across our surroundings** — promoting a cleaner, healthier, and more eco-conscious environment for all.

By engaging in green initiatives, we aim to inspire awareness and collective action to protect and preserve nature for future generations.
""")

# --- Why Donate ---
st.markdown("---")
st.markdown("## 🌿 Why Donate?")
st.markdown("""
**🌱 Plant Trees**  
Your donation directly funds tree planting activities across our local communities.

**💚 Support Nature**  
You're helping build a sustainable future for all.

**🌍 Combat Climate Change**  
Trees absorb CO2, helping to mitigate the effects of global warming.

**💸 Tax Benefits**  
All donations are eligible for tax benefits under Section 80G.
""")

# --- Donation Form ---
st.markdown("---")
st.markdown("## 🤝 Make a Donation")

with st.form("donation_form"):
    name = st.text_input("Full Name")
    email = st.text_input("Email Address")
    phone = st.text_input("Phone Number")
    address = st.text_area("Full Address")

    amount_option = st.radio("Donation Amount (₹)", [500, 1000, 2000, 5000, 10000, "Custom"])
    if amount_option == "Custom":
        custom_amount = st.number_input("Enter custom amount", min_value=1)
        donation_amount = custom_amount
    else:
        donation_amount = amount_option

    st.markdown("### 💳 Payment Details")

    card_number = st.text_input(
        "Card Number", 
        max_chars=19, 
        placeholder="1234 5678 9012 3456"
    )

    expiry_date = st.text_input(
        "Expiry Date (MM/YY)", 
        max_chars=5, 
        placeholder="MM/YY"
    )

    cvv = st.text_input("CVV", max_chars=3, type="password")

    submit = st.form_submit_button("🌳 Donate Now")

# --- Validation Helpers ---
def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def is_valid_card(card):
    return re.match(r"^(\d{4}\s){3}\d{4}$", card.strip())

if submit:
    if not all([name, email, phone, address, card_number, expiry_date, cvv]):
        st.warning("⚠️ Please fill in all fields.")
    elif not is_valid_email(email):
        st.warning("📧 Invalid email format.")
    elif not is_valid_phone(phone):
        st.warning("📱 Phone number must be 10 digits.")
    elif not is_valid_card(card_number):
        st.warning("💳 Card number must be in format: 1234 5678 9012 3456.")
    else:
        donation_record = {
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "amount": donation_amount,
            "card_number": card_number,
            "expiry_date": expiry_date,
            "cvv": cvv,
            "timestamp": datetime.now()
        }
        donation_col.insert_one(donation_record)
        st.success(f"Thank you, {name}! Your donation of ₹{donation_amount} has been recorded.")

# --- Total Trees Planted ---
st.markdown("---")
st.markdown("## 🌳 Trees You've Helped Plant")

donations = donation_col.find()
total_amount = sum(d.get("amount", 0) for d in donations)
trees_planted = total_amount // 100
st.success(f"🎉 Thanks to your support, we've planted **{trees_planted} trees**!")

# --- Feedback Section ---
st.markdown("---")
st.markdown("## ✍️ Share Your Feedback")

with st.form("feedback_form"):
    fb_name = st.text_input("Your Name", key="fb_name")
    fb_message = st.text_area("Your Feedback", key="fb_msg")
    fb_submit = st.form_submit_button("Send Feedback")

if fb_submit:
    if fb_name and fb_message:
        feedback_col.insert_one({
            "name": fb_name,
            "message": fb_message,
            "timestamp": datetime.now()
        })
        st.success("Thank you for your feedback!")
    else:
        st.warning("Please fill in all fields before submitting.")

# --- Contact Info ---
st.markdown("---")
st.markdown("## 📞 Contact Us")
st.markdown("""
📧 Email: papreddy@gmail.com  
📞 Phone: +91 9632082737  
🏢 Address:  
Tree Plantation Office,  
Near Main Circle,  
Green Valley Road,  
Mangalore - 575001, Karnataka, India
""")

# --- Footer ---
st.markdown("---")
st.markdown("<center>© 2025 • Tree Plantation Initiative</center>", unsafe_allow_html=True)

