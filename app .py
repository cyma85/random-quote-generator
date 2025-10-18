# app.py
import streamlit as st
import random
from datetime import datetime

st.set_page_config(page_title="Random Quote Generator", page_icon="💬", layout="centered")

# --- Default quotes (you can add more) ---
DEFAULT_QUOTES = [
    {"quote": "The only limit to our realization of tomorrow is our doubts of today.", "author": "Franklin D. Roosevelt", "tag": "inspirational"},
    {"quote": "Simplicity is the ultimate sophistication.", "author": "Leonardo da Vinci", "tag": "wisdom"},
    {"quote": "Do or do not. There is no try.", "author": "Yoda", "tag": "fun"},
    {"quote": "Life is what happens when you're busy making other plans.", "author": "John Lennon", "tag": "life"},
    {"quote": "You miss 100% of the shots you don't take.", "author": "Wayne Gretzky", "tag": "motivational"},
]

# --- Helpers ---
def get_all_tags(quotes):
    tags = sorted({q.get("tag", "general") for q in quotes})
    return ["All"] + tags

def choose_random(quotes, tag="All"):
    candidates = quotes if tag == "All" else [q for q in quotes if q.get("tag") == tag]
    if not candidates:
        return {"quote": "No quotes found for this tag.", "author": "", "tag": tag}
    return random.choice(candidates)

# --- App UI ---
st.title("💬 Random Quote Generator")
st.write("Simple quote generator you can run locally or deploy to Hugging Face Spaces (Streamlit).")

# Initialize session state for quotes (so user-added quotes persist while the app runs)
if "quotes" not in st.session_state:
    st.session_state.quotes = DEFAULT_QUOTES.copy()
    st.session_state.history = []

# Tag filter
tags = get_all_tags(st.session_state.quotes)
selected_tag = st.selectbox("Filter by tag:", tags)

# Show a new quote
if st.button("Show me a quote ✨") or "current_quote" not in st.session_state:
    st.session_state.current_quote = choose_random(st.session_state.quotes, selected_tag)
    # push to history with timestamp
    st.session_state.history.insert(0, {
        "quote": st.session_state.current_quote["quote"],
        "author": st.session_state.current_quote.get("author", ""),
        "tag": st.session_state.current_quote.get("tag", ""),
        "time": datetime.utcnow().isoformat() + "Z"
    })

q = st.session_state.current_quote
st.markdown(f"### “{q['quote']}”")
if q.get("author"):
    st.markdown(f"— *{q['author']}*")
if q.get("tag"):
    st.caption(f"tag: {q['tag']}")

# Download button (download the quote text)
download_text = f"\"{q['quote']}\" — {q.get('author','')}\n(tag: {q.get('tag','')})"
st.download_button("Download this quote", data=download_text, file_name="quote.txt")

st.divider()

# Add your own quote
st.subheader("Add your own quote")
with st.form("add_quote_form", clear_on_submit=True):
    new_quote_text = st.text_area("Quote", height=100, placeholder="Type the quote here...")
    new_author = st.text_input("Author (optional)")
    new_tag = st.text_input("Tag (optional) — e.g. motivational, life, fun")
    submitted = st.form_submit_button("Add quote")
    if submitted:
        if not new_quote_text.strip():
            st.warning("Please enter a quote before submitting.")
        else:
            new_item = {"quote": new_quote_text.strip(), "author": new_author.strip(), "tag": new_tag.strip() or "general"}
            st.session_state.quotes.append(new_item)
            st.success("Quote added! It will be available immediately.")
            # update tag selector options (refresh)
            tags = get_all_tags(st.session_state.quotes)

st.divider()

# Small history panel
with st.expander("Recent quotes shown (history)"):
    if st.session_state.history:
        for h in st.session_state.history[:10]:
            st.write(f"“{h['quote']}” — *{h.get('author','')}*  ·  `{h['tag']}`  ·  `{h['time']}`")
    else:
        st.write("No history yet. Click **Show me a quote** to start.")

st.caption("Built with Streamlit — deploy to Hugging Face Spaces by adding these files to a new Space.")
