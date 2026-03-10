import streamlit as st
from predict_priority import predict_priority
from complaint_system import register_complaint,track_complaint
from chatbot import ask_chatbot

st.title("AI Powered E-Governance Platform")

menu = st.sidebar.selectbox(
    "menu",

    [
        "Home",
        "Register Complaint",
        "Track Complaint",
        "AI Chatbot"
    ]
)

# Home

if menu == "Home":

    st.header("Welcome to AI E-Governance Portal")

    st.write("""
    This platform allows citizens to:

    • Register complaints
    • Track complaint status
    • Interact with AI chatbot

    Powered by Artificial Intelligence.
    """)

# COMPLAINT REGISTRATION

elif menu == "Register Complaint":

    st.header("Complaint Registration")

    department = st.selectbox(

        "Select Department",

        [
            "Water Department",
            "Electricity Department",
            "Road Transport",
            "Sanitation",
            "Public Safety"
        ]

    )

    description = st.text_area("Describe your issue")

    if st.button("Submit Complaint"):

        priority = predict_priority(description)

        complaint_id = register_complaint(

            department,
            description,
            priority
        )

        st.success("Complaint Registered Successfully!")

        st.write("Your Complaint ID:", complaint_id)
        st.write("priority:", priority)
        st.write("status: pending")


elif menu == "Track Complaint":

    st.header("Track Complaint")

    complaint_id = st.text_input("Enter Complaint ID")

    if st.button("Track"):

        status = track_complaint(complaint_id)

        st.write("Complaint Status:", status)


elif menu == "AI Chatbot":

    st.header("AI E-Governance Assistant")

    user_question = st.text_input("Ask your question")

    if st.button("ASK AI"):

        response = ask_chatbot(user_question)

        st.write("AI Response:", response)