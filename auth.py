import streamlit as st

try:
    from supabase import create_client  # type: ignore
except ImportError:
    create_client = None  # type: ignore


def get_supabase():

    try:
        if create_client is None:
            return None
        
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]

        return create_client(url, key)

    except Exception:
        return None


def login_user(email, password):

    supabase = get_supabase()

    if supabase is None:
        return False, "Supabase is not configured."

    try:

        response = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })

        if response.user:

            st.session_state.user = response.user
            st.session_state.logged_in = True

            return True, "Login successful."

        return False, "Invalid email or password."

    except Exception as error:

        return False, str(error)


def signup_user(email, password):

    supabase = get_supabase()

    if supabase is None:
        return False, "Supabase is not configured."

    try:

        response = supabase.auth.sign_up({
            "email": email,
            "password": password
        })

        if response.user:

            return True, (
                "Account created successfully. "
                "Please check your email if confirmation is enabled."
            )

        return False, "Could not create account."

    except Exception as error:

        return False, str(error)


def logout_user():

    supabase = get_supabase()

    if supabase:

        try:
            supabase.auth.sign_out()
        except Exception:
            pass

    st.session_state.logged_in = False
    st.session_state.user = None

    st.rerun()


def show_auth_page():

    st.markdown("""
    <style>

    .login-wrapper {
        max-width: 500px;
        margin: 50px auto;
        padding: 40px;

        background: rgba(255,255,255,.82);

        border-radius: 30px;

        box-shadow:
            0 25px 70px rgba(30,41,59,.12);

        backdrop-filter: blur(20px);

        text-align: center;
    }

    .login-icon {
        font-size: 55px;
        margin-bottom: 10px;
    }

    .login-title {
        font-size: 34px;
        font-weight: 900;
    }

    .login-subtitle {
        color: #64748b;
        margin-bottom: 25px;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="login-wrapper">

        <div class="login-icon">
            🎓
        </div>

        <div class="login-title">
            StudyMate AI
        </div>

        <div class="login-subtitle">
            Your personal AI study companion
        </div>

    </div>
    """, unsafe_allow_html=True)

    tab_login, tab_signup = st.tabs([
        "🔐 Login",
        "✨ Create Account"
    ])

    with tab_login:

        email = st.text_input(
            "📧 Email",
            placeholder="Enter your email",
            key="login_email"
        )

        password = st.text_input(
            "🔒 Password",
            type="password",
            placeholder="Enter your password",
            key="login_password"
        )

        if st.button(
            "🚀 Login",
            use_container_width=True
        ):

            if not email or not password:

                st.warning(
                    "Please enter email and password."
                )

            else:

                with st.spinner("Signing you in..."):

                    success, message = login_user(
                        email,
                        password
                    )

                if success:

                    st.success(message)

                    st.rerun()

                else:

                    st.error(message)

    with tab_signup:

        email = st.text_input(
            "📧 Email",
            placeholder="Enter your email",
            key="signup_email"
        )

        password = st.text_input(
            "🔒 Password",
            type="password",
            placeholder="Create a password",
            key="signup_password"
        )

        confirm_password = st.text_input(
            "🔒 Confirm Password",
            type="password",
            placeholder="Repeat your password",
            key="confirm_password"
        )

        if st.button(
            "✨ Create Account",
            use_container_width=True
        ):

            if not email or not password:

                st.warning(
                    "Please fill all fields."
                )

            elif password != confirm_password:

                st.error(
                    "Passwords do not match."
                )

            elif len(password) < 6:

                st.error(
                    "Password must contain at least 6 characters."
                )

            else:

                with st.spinner(
                    "Creating your account..."
                ):

                    success, message = signup_user(
                        email,
                        password
                    )

                if success:

                    st.success(message)

                else:

                    st.error(message)