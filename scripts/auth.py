
import sqlite3
import hashlib
import secrets
import hmac
import streamlit as st

from pathlib import Path
from contextlib import closing


# Database location
USER_DB = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "processed"
    / "users.db"
)


# Create the users table
def init_user_database():

    USER_DB.parent.mkdir(parents=True, exist_ok=True)

    with closing(sqlite3.connect(USER_DB)) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL
            )
        """)

        conn.commit()


# Hash passwords before storing them
def hash_password(password, salt):

    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        600000
    ).hex()


# Register a new user
def create_user(username, password):

    salt = secrets.token_hex(16)
    password_hash = hash_password(password, salt)

    try:

        with closing(sqlite3.connect(USER_DB)) as conn:

            conn.execute("""
                INSERT INTO users (username, password_hash, salt)
                VALUES (?, ?, ?)
            """, (username, password_hash, salt))

            conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False


# Verify login credentials
def verify_user(username, password):

    with closing(sqlite3.connect(USER_DB)) as conn:

        user = conn.execute("""
            SELECT password_hash, salt
            FROM users
            WHERE username = ?
        """, (username,)).fetchone()

    if user is None:
        return False

    stored_hash, salt = user

    entered_hash = hash_password(password, salt)

    return hmac.compare_digest(stored_hash, entered_hash)


# Display the login and registration forms
def show_login_page():

    # Login page styling
    st.markdown("""
    <style>
        /* Center the login page content */
        .login-title {
            text-align: center;
            color: #1DB954;
        }

        .login-description {
            text-align: center;
            color: #B3B3B3;
            margin-bottom: 25px;
        }

        /* Spotify green form buttons */
        div[data-testid="stFormSubmitButton"] button {
            background-color: #1DB954;
            color: #000000;
            border: none;
            width: 100%;
            min-height: 45px;
            font-weight: 600;
        }

        div[data-testid="stFormSubmitButton"] button:hover {
            background-color: #1ED760;
            color: #000000;
            border: none;
        }

        /* Center the tabs */
        div[data-testid="stTabs"] button {
            justify-content: center;
        }
    </style>
    """, unsafe_allow_html=True)

    # Create a centered, narrower login area
    left, center, right = st.columns([1, 1.2, 1])

    with center:

        st.markdown(
            '<h1 class="login-title">'
            'Spotify Popularity Analytics</h1>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<p class="login-description">'
            'Sign in to explore the music analytics dashboard.'
            '</p>',
            unsafe_allow_html=True
        )

        tab_login, tab_register = st.tabs([
            "Sign in", "Register"
        ])

        # Login form
        with tab_login:

            with st.form("login_form", clear_on_submit=True):

                username = st.text_input(
                    "Username",
                    placeholder="Enter your username"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                submitted = st.form_submit_button("Sign in")

            if submitted:

                if verify_user(username.strip(), password):

                    st.session_state["logged_in"] = True
                    st.session_state["username"] = username.strip()

                    st.rerun()

                else:

                    st.error("Invalid username or password.")

        # Registration form
        with tab_register:

            with st.form("register_form", clear_on_submit=True):

                new_username = st.text_input(
                    "Choose a username"
                )

                new_password = st.text_input(
                    "Choose a password",
                    type="password"
                )

                confirm_password = st.text_input(
                    "Confirm password",
                    type="password"
                )

                registered = st.form_submit_button("Register")

            if registered:

                if not new_username.strip():

                    st.error("Username cannot be empty.")

                elif len(new_password) < 8:

                    st.error(
                        "Password must contain at least 8 characters."
                    )

                elif new_password != confirm_password:

                    st.error("Passwords do not match.")

                elif create_user(
                    new_username.strip(), new_password
                ):

                    st.success(
                        "Account created successfully. "
                        "You can now sign in."
                    )

                else:

                    st.error("Username already exists.")


# Check whether the user is logged in
def require_login():

    init_user_database()

    if not st.session_state.get("logged_in", False):

        show_login_page()

        st.stop()


# Display the logged-in user and logout button
def show_logout():

    st.sidebar.header("Account")

    st.sidebar.write(
        f"Signed in as **{st.session_state['username']}**"
    )

    if st.sidebar.button("Logout"):

        st.session_state["logged_in"] = False
        st.session_state["username"] = None

        st.rerun()

    st.sidebar.divider()
