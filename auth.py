import streamlit as st
import time
import base64
import os

def get_base64_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def init_user_db():
    if 'users_db' not in st.session_state:
        # Default admin user
        st.session_state['users_db'] = {"admin": "admin"}

def check_credentials(username, password):
    init_user_db()
    db = st.session_state['users_db']
    return username in db and db[username] == password

def set_bg_and_style():
    # Set Background Image for Login Page
    try:
        # Use absolute path relative to this script
        bg_file = os.path.join(os.path.dirname(__file__), "tcs_office_v1.png")
        
        # Debug info
        print(f"Loading background from: {bg_file}")
        
        if not os.path.exists(bg_file):
             error_msg = f"Background image file not found at: {bg_file}"
             print(error_msg)
             st.error(error_msg)
             return None

        img_b64 = get_base64_bin_file(bg_file)
        
        st.markdown(f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@700;800&display=swap');
        
        /* Main Background - Apply only to main container to avoid overlap/duplication */
        .stApp {{
            background-color: #0a192f; /* Fallback Deep Navy Color */
            background-image: url("data:image/png;base64,{img_b64}");
            background-size: cover;
            background-position: left center; /* Ensure Left side (TCS logo) is visible */
            background-repeat: no-repeat;
            background-attachment: fixed;
            font-family: 'Nunito', sans-serif !important;
        }}
        
        /* Header Transparency */
        [data-testid="stHeader"] {{
            background-color: rgba(0,0,0,0);
        }}
        
        /* Glassmorphism Login Card */
        div[data-testid="stForm"] {{
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05)) !important;
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border-radius: 20px;
            padding: 40px;
            border: 1px solid rgba(255, 255, 255, 0.18);
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        }}
        
        /* Input Fields Styling (Rounded, White) */
        .stTextInput input {{
            border-radius: 25px !important;
            padding: 10px 15px !important;
            border: none !important;
            background-color: white !important; /* Force White Input */
            color: #333 !important;
            font-family: 'Nunito', sans-serif !important;
        }}
        
        /* Button Styling (Blue, Rounded) */
        .stButton button {{
            border-radius: 25px !important;
            background-color: #0078d4 !important; /* Azure Blue */
            color: white !important;
            font-weight: bold !important;
            border: none !important;
            padding: 10px 20px !important;
            width: 100%; /* Full Width */
            transition: all 0.3s ease;
            font-family: 'Nunito', sans-serif !important;
        }}
        
        .stButton button:hover {{
            background-color: #106ebe !important;
            transform: scale(1.02);
        }}
        
        /* Link Button Styling */
        .auth-link {{
            background: none!important;
            border: none;
            padding: 0!important;
            color: #ffffff !important; /* White text for glass bg */
            text-decoration: underline;
            cursor: pointer;
            border-bottom: 1px solid #ffffff;
            font-family: 'Nunito', sans-serif !important;
        }}
        </style>
        """, unsafe_allow_html=True)
        
        return True # Return success
    except Exception as e:
        st.error(f"Error loading background: {str(e)}")
        print(f"Error loading background: {e}")
        return None

def _render_login():
    logo_b64 = set_bg_and_style() # Get logo b64 if available
    
    col1, col2 = st.columns([3, 2]) 
    
    with col1:
        st.write("") 

    with col2:
        st.write("") # Top Spacer
        st.write("")
        st.write("")
        
        # Dark Text for Right Side (Window Background)
        st.markdown("<h1 style='text-align: center; color: #001b3d !important; font-family: \"Nunito\", sans-serif; font-size: 3.5rem; font-weight: 800; line-height: 1.1;'>AI Agent TINA</h1>", unsafe_allow_html=True)
        st.markdown("<h3 style='text-align: center; color: #001b3d !important; font-family: \"Nunito\", sans-serif; font-weight: 700; margin-top: -10px; margin-bottom: 20px; letter-spacing: 0.5px;'>TCS Intelligent Neural Agent</h3>", unsafe_allow_html=True)
        
        st.write("")
        with st.form("login_form"):
            st.markdown("<h3 style='text-align: center; color: #001b3d !important; font-family: \"Nunito\", sans-serif; font-weight: 700; margin-bottom: 20px;'>Login to continue</h3>", unsafe_allow_html=True)

            # Visible Labels as per screenshot
            username = st.text_input("Username", placeholder="Username")
            st.write("")
            password = st.text_input("Password", type="password", placeholder="Password")
            
            st.write("")
            st.write("")
            
            # Login Button: White with Dark Text
            st.write("")
            submit_button = st.form_submit_button("Login", use_container_width=True)
            
            if submit_button:
                if check_credentials(username, password):
                    st.success("Login Successful!")
                    time.sleep(0.5)
                    st.session_state['authenticated'] = True
                    st.session_state['username'] = username
                    st.rerun()
                else:
                    st.error("Invalid Username or Password")

        st.write("")
        
        # Footer Buttons (Purple/Magenta)
        # Using columns for the two buttons
        b_col1, b_col2 = st.columns(2)
        with b_col1:
            st.markdown("""
                <a href="#" target="_self" style="text-decoration: none;">
                    <div style="
                        background-color: #5b0f6b; 
                        color: white; 
                        border-radius: 20px; 
                        padding: 10px; 
                        text-align: center;
                        font-weight: bold;
                        font-family: 'Nunito', sans-serif;
                        font-size: 0.75rem;
                        cursor: pointer;
                        box-shadow: 0 4px 6px rgba(0,0,0,0.2);">
                        START A NEW ACCOUNT
                    </div>
                </a>
            """, unsafe_allow_html=True)
        with b_col2:
            st.markdown("""
                <a href="#" target="_self" style="text-decoration: none;">
                    <div style="
                        background-color: #5b0f6b; 
                        color: white; 
                        border-radius: 20px; 
                        padding: 10px; 
                        text-align: center;
                        font-weight: bold;
                        font-family: 'Nunito', sans-serif;
                        font-size: 0.75rem;
                        cursor: pointer;
                        box-shadow: 0 4px 6px rgba(0,0,0,0.2);">
                        FORGOT PASSWORD?
                    </div>
                </a>
            """, unsafe_allow_html=True)

    # CSS overrides for button colors specifically
    st.markdown("""
    <style>
    /* Override Streamlit Form Submit Button to be White with Dark Text */
    div[data-testid="stForm"] .stButton button {
        background-color: #ffffff !important;
        color: #001b3d !important;
        border: none !important;
        font-weight: 800 !important;
    }
    div[data-testid="stForm"] .stButton button:hover {
        background-color: #f0f0f0 !important;
        color: #000000 !important;
    }
    
    /* Input Label Color */
    .stTextInput label {
        color: #001b3d !important;
        font-weight: 600;
        font-size: 0.9rem !important;
    }
    </style>
    """, unsafe_allow_html=True)

def _render_signup():
    col1, col2 = st.columns([3, 2]) 
    with col2:
        st.write("")
        st.write("")
        st.markdown("<h1 style='text-align: left; color: #1e3a8a;'>Create Account</h1>", unsafe_allow_html=True)
        st.markdown("<h4 style='text-align: left; color: #64748b;'>Join the Ops Commander</h4>", unsafe_allow_html=True)
        
        with st.form("signup_form"):
            new_user = st.text_input("Choose Username")
            new_pass = st.text_input("Choose Password", type="password")
            confirm_pass = st.text_input("Confirm Password", type="password")
            
            st.write("")
            if st.form_submit_button("Sign Up", use_container_width=False):
                if new_pass != confirm_pass:
                    st.error("Passwords do not match!")
                elif not new_user or not new_pass:
                    st.error("Please fill all fields")
                else:
                    # Save to In-Memory DB
                    init_user_db()
                    if new_user in st.session_state['users_db']:
                        st.error("Username already exists!")
                    else:
                        st.session_state['users_db'][new_user] = new_pass
                        st.success("Account created! Please log in.")
                        time.sleep(1)
                        st.session_state['auth_page'] = 'login'
                        st.rerun()
                    
        if st.button("← Back to Login", key="back_login_1"):
            st.session_state['auth_page'] = 'login'
            st.rerun()

def _render_reset():
    col1, col2 = st.columns([3, 2]) 
    with col2:
        st.write("")
        st.write("")
        st.markdown("<h1 style='text-align: left; color: #1e3a8a;'>Recovery</h1>", unsafe_allow_html=True)
        st.markdown("<h4 style='text-align: left; color: #64748b;'>Reset your password</h4>", unsafe_allow_html=True)
        
        with st.form("reset_form"):
            email = st.text_input("Enter your Email/Username")
            
            st.write("")
            if st.form_submit_button("Send Reset Link", use_container_width=False):
                if email:
                    st.success(f"Recovery link sent to {email} (Simulated)")
                else:
                    st.error("Please enter an email")
                    
        if st.button("← Back to Login", key="back_login_2"):
            st.session_state['auth_page'] = 'login'
            st.rerun()

def login_ui():
    # Ensure state exists
    if 'auth_page' not in st.session_state:
        st.session_state['auth_page'] = 'login'
        
    set_bg_and_style()
    
    if st.session_state['auth_page'] == 'login':
        _render_login()
    elif st.session_state['auth_page'] == 'signup':
        _render_signup()
    elif st.session_state['auth_page'] == 'reset':
        _render_reset()
