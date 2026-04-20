import streamlit as st
import pandas as pd

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(page_title="Petal & Page Library", page_icon="🌸", layout="wide")

# --- 2. ADORABLE CUSTOM STYLING ---
st.markdown("""
    <style>
    .main {
        background-color: #fffafb;
    }
    .stButton>button {
        border-radius: 20px;
        background-color: #ffb7c5;
        color: white;
        border: none;
        width: 100%;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #ff8da1;
        transform: scale(1.02);
    }
    h1 {
        color: #d63384;
        font-family: 'Comic Sans MS', cursive, sans-serif;
        text-align: center;
    }
    [data-testid="stSidebar"] {
        background-color: #ffe5ec;
    }
    </style>
""", unsafe_allow_html=True)

# --- 3. DATA INITIALIZATION ---
if 'books' not in st.session_state:
    st.session_state.books = pd.DataFrame([
        {"ID": 101, "Title": "The Secret Garden", "Author": "Frances Hodgson Burnett", "Status": "Available"},
        {"ID": 102, "Title": "Pride and Prejudice", "Author": "Jane Austen", "Status": "Borrowed"},
        {"ID": 103, "Title": "A Little Princess", "Author": "Frances Hodgson Burnett", "Status": "Available"},
        {"ID": 104, "Title": "Alice in Wonderland", "Author": "Lewis Carroll", "Status": "Available"}
    ])

# --- 4. LOGIN SYSTEM ---
st.sidebar.title("🌸 Library Portal")
user_role = st.sidebar.selectbox("Login as:", ["Member", "Admin"])

access_granted = False
if user_role == "Admin":
    password = st.sidebar.text_input("Enter Admin Password", type="password")
    if password == "admin123":
        access_granted = True
    else:
        st.sidebar.warning("Enter password to unlock Admin tools.")
else:
    access_granted = True

# --- 5. SIDEBAR NAVIGATION ---
if access_granted:
    if user_role == "Admin":
        menu = ["Dashboard", "Manage Inventory"]
    else:
        menu = ["Home", "Browse Collection", "Borrow/Return"]
    choice = st.sidebar.radio("Navigation", menu)
else:
    choice = "Home"

# --- 6. HOME PAGE ---
if choice == "Home":
    st.title("🌸 Welcome to Petal & Page Library")

    # Main Banner Image
    st.image(
        "https://images.unsplash.com/photo-1507842217343-583bb7270b66",
        use_container_width=True
    )

    st.write("## ✨ A Cozy Place for Book Lovers")

    # Image Gallery
    col1, col2, col3 = st.columns(3)

    with col1:
        st.image("https://images.unsplash.com/photo-1524985069026-dd778a71c7b4", use_container_width=True)
    with col2:
        st.image("https://images.unsplash.com/photo-1512820790803-83ca734da794", use_container_width=True)
    with col3:
        st.image("https://images.unsplash.com/photo-1495446815901-a7297e633e8d", use_container_width=True)

    st.write("---")

    # Description Section
    col1, col2 = st.columns([2,1])

    with col1:
        st.write("""
        ### Hello Reader! 📖💖

        Welcome to your dreamy digital library 🌸  
        Discover magical stories, timeless classics, and cozy reads.

        📚 Browse books  
        🔄 Borrow & return easily  
        💡 Enjoy a peaceful reading vibe  

        Your next favorite book is waiting here!
        """)

    with col2:
        st.info("💡 Tip: Visit 'Browse Collection' to explore books!")

# --- BROWSE COLLECTION ---
elif choice == "Browse Collection":
    st.title("📚 Library Collection")

    search = st.text_input("🔍 Search book or author...")

    df_display = st.session_state.books.copy()
    if search:
        df_display = df_display[
            df_display['Title'].str.contains(search, case=False) |
            df_display['Author'].str.contains(search, case=False)
        ]

    st.dataframe(df_display, use_container_width=True)

# --- BORROW/RETURN ---
elif choice == "Borrow/Return":
    st.title("🔄 Borrow or Return")

    book_titles = st.session_state.books['Title'].tolist()
    selected_book = st.selectbox("Select Book:", book_titles)
    action = st.radio("Action:", ["Borrow", "Return"], horizontal=True)

    if st.button("Confirm ✨"):
        mask = st.session_state.books['Title'] == selected_book
        current_status = st.session_state.books.loc[mask, 'Status'].item()

        if action == "Borrow":
            if current_status == "Available":
                st.session_state.books.loc[mask, 'Status'] = "Borrowed"
                st.balloons()
                st.success(f"You borrowed '{selected_book}' 📖")
            else:
                st.error("Book already borrowed!")

        else:
            if current_status == "Borrowed":
                st.session_state.books.loc[mask, 'Status'] = "Available"
                st.success("Book returned successfully ✨")
            else:
                st.info("Book already available!")

# --- ADMIN DASHBOARD ---
elif choice == "Dashboard" and access_granted:
    st.title("⚙️ Admin Dashboard")

    col1, col2, col3 = st.columns(3)

    total = len(st.session_state.books)
    borrowed = len(st.session_state.books[st.session_state.books['Status'] == "Borrowed"])

    col1.metric("Total Books", total)
    col2.metric("Borrowed", borrowed)
    col3.metric("Available", total - borrowed)

    st.write("---")
    st.table(st.session_state.books)

# --- ADMIN INVENTORY ---
elif choice == "Manage Inventory" and access_granted:
    st.title("➕ Add New Book")

    with st.form("form", clear_on_submit=True):
        title = st.text_input("Title")
        author = st.text_input("Author")
        book_id = st.number_input("Book ID", min_value=100, max_value=999)

        if st.form_submit_button("Add Book 🌸"):
            if title and author:
                new = {"ID": book_id, "Title": title, "Author": author, "Status": "Available"}
                st.session_state.books = pd.concat(
                    [st.session_state.books, pd.DataFrame([new])],
                    ignore_index=True
                )
                st.success("Book added successfully!")
            else:
                st.error("Fill all fields!")

# --- FOOTER ---
st.sidebar.write("---")
st.sidebar.caption("Made with 💖")