import streamlit as st

st.set_page_config(page_title="User Form", page_icon="📝", layout="centered")


def user_form():

    st.title("📝 User Form")

    # FORM START
    with st.form("user_form"):

        st.subheader("🔐 Login Information")
        col1, col2 = st.columns(2)
        with col1:
            username = st.text_input("Username")
        with col2:
            password = st.text_input("Password", type="password")

        st.write("---")

        st.subheader("🧑 User Details")
        full_name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")

        st.write("---")

        st.subheader("📍 Address")
        col3, col4 = st.columns(2)
        with col3:
            city = st.text_input("City")
        with col4:
            state = st.text_input("State")

        address = st.text_area("Full Address")

        st.write("---")

        submitted = st.form_submit_button("Submit Form")

    # After submit
    if submitted:
        st.success("Form submitted successfully!")
        st.session_state["form_data"] = {
            "username": username,
            "fullname": full_name,
            "email": email,
            "phone": phone,
            "city": city,
            "state": state,
            "address": address,
        }
        st.rerun()


def show_result():
    st.title("🎉 Form Submitted Successfully!")

    data = st.session_state["form_data"]

    st.write("### User Information")
    st.write(f"👤 **Name:** {data['fullname']}")
    st.write(f"📧 **Email:** {data['email']}")
    st.write(f"📱 **Phone:** {data['phone']}")
    st.write(f"🏙 **City:** {data['city']}")
    st.write(f"🌍 **State:** {data['state']}")
    st.write(f"📦 **Address:** {data['address']}")

    if st.button("Fill Again"):
        st.session_state.clear()
        st.rerun()


# INITIAL RUN
if "form_data" not in st.session_state:
    user_form()
else:
    show_result()
