import random
import time
import streamlit as st

st.title("Welcome to the ATM")

# 1. Initialize session state variables to remember progress across reruns
if "loaded" not in st.session_state:
    st.session_state.loaded = False
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "attempts" not in st.session_state:
    st.session_state.attempts = 0
if "locked_out" not in st.session_state:
    st.session_state.locked_out = False
if "action_count" not in st.session_state:
    st.session_state.action_count = 0

ausername = "Shaurya"
apassword = "Shaurya"

# 2. Loading sequence (runs once at the very beginning)
if not st.session_state.loaded:
    randomnumber = random.randint(1, 10)
    coolpercent = randomnumber
    status_text = st.empty()
    for i in range(1, 6):
        status_text.write(f"Loading... **{coolpercent}%**")
        coolpercent += randomnumber
        time.sleep(0.3)
    status_text.write("**100%!**")
    time.sleep(0.5)
    st.session_state.loaded = True
    st.rerun()

# 3. Check if the user is locked out
if st.session_state.locked_out:
    st.error("Access denied! You have used all your attempts or reached your session limit.")
    if st.button("Restart App"):
        st.session_state.clear()
        st.rerun()

# 4. Login Screen
elif not st.session_state.logged_in:
    st.subheader("Please Log In")
    username = st.text_input("Enter your username here:")
    password = st.text_input("Enter your password here:", type="password")

    if st.button("Login"):
        if username == ausername and password == apassword:
            st.session_state.logged_in = True
            st.success("Good job, you got the username! You are logged in!!")
            st.rerun()
        else:
            st.session_state.attempts += 1
            if username != ausername:
                st.error("Wrong username!!!!!!!!!!!!!!!!!!!!")
            else:
                st.error("Wrong password!")

            if st.session_state.attempts >= 3:
                st.session_state.locked_out = True
                st.rerun()
            else:
                st.warning(f"Attempts remaining: {3 - st.session_state.attempts}")

# 5. Main Menu (Once logged in)
else:
    st.success("You are logged in!!")
    choice = st.radio(
        "You can now either:",
        ["View my email", "Compose email", "Logout"]
    )

    if choice == "View my email":
        if st.button("Check Inbox"):
            st.info("You have no emails!")
            st.session_state.action_count += 1

    elif choice == "Compose email":
        with st.form("email_form"):
            person = st.text_input("Who do you want to send it to?")
            subject = st.text_input("Now the subject?")
            message = st.text_area("Now what message do you want to send?")
            check = st.radio("Do you want to send this email?", ["Yes", "No"])
            submitted = st.form_submit_button("Submit")

            if submitted:
                if check == "Yes":
                    st.success(f"Ok, sent to {person}!")
                else:
                    st.warning("It is now deleted")
                st.session_state.action_count += 1

    elif choice == "Logout":
        if st.button("Confirm Logout"):
            st.write("Ok, bye!")
            st.session_state.logged_in = False
            st.session_state.attempts = 0
            st.session_state.action_count = 0
            st.rerun()

    # Enforce the 3-action limit from your original loops
    if st.session_state.action_count >= 3:
        st.warning("You have reached the maximum number of actions (3). Logging out...")
        st.session_state.locked_out = True
        st.rerun()
