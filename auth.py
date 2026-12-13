
import streamlit as st

from database import (
    create_database,
    register_user,
    login_user
)


def show_auth_page():

    create_database()

    # PAGE STYLING
    st.markdown("""
        <style>
        .stApp {
            background-color: #F5F7FB;
        }
        </style>
    """, unsafe_allow_html=True)

    # BRANDING
    st.markdown(
        "<h1 style='text-align: center;'>CareerMate AI</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align: center; color: #64748B;'>"
        "YOUR CAREER DEVELOPMENT PLATFORM</p>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align: center; color: #64748B;'>"
        "Build your career with confidence. Analyse your resume, "
        "explore opportunities and prepare for your professional journey."
        "</p>",
        unsafe_allow_html=True
    )

    # AUTHENTICATION CONTAINER
    col1, col2, col3 = st.columns([1, 1.5, 1])

    with col2:

        with st.container(border=True):

            login_tab, register_tab = st.tabs(
                ["Login", "Create Account"]
            )

            # Keep your existing login_tab and register_tab code here

            # ==================================
            # LOGIN
            # ==================================

            with login_tab:

                st.subheader("Welcome Back")

                st.caption(
                    "Log in to continue your career development journey."
                )

                with st.form("login_form"):

                    email = st.text_input(
                        "Email Address",
                        placeholder="Enter your email"
                    )

                    password = st.text_input(
                        "Password",
                        type="password",
                        placeholder="Enter your password"
                    )

                    submit = st.form_submit_button(
                        "Sign In",
                        use_container_width=True
                    )

                    if submit:

                        if not email.strip() or not password:

                            st.warning(
                                "Please enter your email and password."
                            )

                        else:

                            user = login_user(
                                email.strip(),
                                password
                            )

                            if user:

                                st.session_state.logged_in = True
                                st.session_state.user_id = user[0]
                                st.session_state.user_name = user[1]
                                st.session_state.user_email = user[2]

                                st.rerun()

                            else:

                                st.error(
                                    "Invalid email or password."
                                )

            # ==================================
            # REGISTRATION
            # ==================================

            with register_tab:

                st.subheader("Create Your Account")

                st.caption(
                    "Join CareerMate AI and start building your career."
                )

                with st.form("register_form"):

                    name = st.text_input(
                        "Full Name",
                        placeholder="Enter your full name"
                    )

                    email = st.text_input(
                        "Email Address",
                        placeholder="Enter your email"
                    )

                    password = st.text_input(
                        "Create Password",
                        type="password",
                        placeholder="Minimum 8 characters"
                    )

                    confirm = st.text_input(
                        "Confirm Password",
                        type="password",
                        placeholder="Re-enter your password"
                    )

                    submit = st.form_submit_button(
                        "Create Account",
                        use_container_width=True
                    )

                    if submit:

                        if not name.strip() or not email.strip() or not password or not confirm:

                            st.warning(
                                "Please complete all fields."
                            )

                        elif "@" not in email or "." not in email.split("@")[-1]:

                            st.warning(
                                "Please enter a valid email address."
                            )

                        elif len(password) < 8:

                            st.warning(
                                "Password must contain at least 8 characters."
                            )

                        elif password != confirm:

                            st.error(
                                "Passwords do not match."
                            )

                        else:

                            success = register_user(
                                name.strip(),
                                email.strip(),
                                password
                            )

                            if success:

                                st.success(
                                    "Account created successfully! "
                                    "Please log in."
                                )

                            else:

                                st.error(
                                    "This email is already registered."
                                )

    # ======================================
    # FOOTER
    # ======================================

    st.markdown("""
    <div style="
        text-align:center;
        color:#94A3B8;
        font-size:12px;
        padding:25px;
    ">
        CareerMate AI | AI-Powered Career Development
    </div>
    """, unsafe_allow_html=True)
