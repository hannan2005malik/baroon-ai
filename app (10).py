import re
import urllib.parse
from datetime import date, timedelta

import streamlit as st

OWNER = "Abdullah Tariq"
PHONE = "03236467777"
WA = "923236467777"
SITE = "https://baroon.pk/"

st.set_page_config(page_title="Baroon AI", page_icon="🌿", layout="wide")

PRODUCTS = [
    ("Nested Coffee Table Set", "₨17,990 – ₨21,990", "table", "🪑"),
    ("Hanging Outdoor Umbrellas Garden", "₨110,000", "umbrella", "⛱️"),
    ("Rattan 7-piece Outdoor Patio Sofa Sectional – Blue", "₨32,500", "sofa", "🛋️"),
    ("Garden Patio Restaurant Cafe Hotel Sunbrella", "₨130,000", "umbrella", "⛱️"),
    ("Rattan 7-piece Outdoor Patio Sofa Sectional – Red", "₨27,500", "sofa", "🛋️"),
    ("Outdoor 4-piece All-weather Wicker Patio Sectional Sofa Set", "₨130,000", "sofa", "🛋️"),
    ("Rattan 3-Piece Patio Sectional Sofa Set – Grey", "₨110,000", "sofa", "🛋️"),
]
NOTE = "Prices as listed on baroon.pk and may change."

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Source+Sans+3:ital,wght@0,400;0,600;1,400&display=swap');
html, body, [class*="css"] { font-family: 'Source Sans 3', sans-serif; }
[data-testid="stAppViewContainer"] {
  background: radial-gradient(ellipse at 15% 0%, #1d1654 0%, #0b0825 45%, #05040f 100%);
}
[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] { background: linear-gradient(180deg, #0a0820 0%, #1a1450 100%); border-right: 1px solid rgba(255,255,255,.12); }
[data-testid="stSidebar"] * { color: #eceaff; }
h1, h2, h3, p, label, span, div { color: #eceaff; }
.brand { font-size: 1.15rem; font-weight: 700; margin-top: .4rem; }
.tag { color: #9a96c8; font-size: .92rem; margin-bottom: .6rem; }
.title { font-family: 'Cinzel', serif; font-weight: 700; text-align: center; letter-spacing: .22em;
  font-size: clamp(2.4rem, 7vw, 4.6rem); color: #f1dc94; text-shadow: 0 0 28px rgba(241,220,148,.35); margin: 1.2rem 0 .2rem; }
.sub { text-align: center; font-style: italic; letter-spacing: .18em; color: #7f9cff; font-size: 1.15rem; margin-bottom: 2.2rem; }
.orbwrap { display: flex; justify-content: center; margin: 1rem 0 .8rem; }
.orb { position: relative; width: 300px; height: 300px; display: grid; place-items: center; }
.orb i { position: absolute; border-radius: 50%; border: 1px solid rgba(190,180,255,.16); animation: pulse 4s ease-in-out infinite; }
.orb i:nth-child(1) { inset: 0; } .orb i:nth-child(2) { inset: 28px; animation-delay: .4s; border-color: rgba(241,220,148,.14); }
.orb i:nth-child(3) { inset: 56px; animation-delay: .8s; }
.core { width: 130px; height: 130px; border-radius: 50%; border: 1px solid rgba(241,220,148,.45);
  background: radial-gradient(circle at 40% 30%, #2d2680, #130f40); display: grid; place-items: center; font-size: 3rem;
  box-shadow: 0 0 60px rgba(120,100,255,.35); }
@keyframes pulse { 0%,100% { opacity: .55; transform: scale(1); } 50% { opacity: 1; transform: scale(1.025); } }
.status { text-align: center; letter-spacing: .08em; font-weight: 600; font-size: .95rem; margin-bottom: 1.6rem; }
.status b { color: #5fd18b; }
.grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; max-width: 1000px; margin: 0 auto 1.6rem; }
.card { background: rgba(28,20,78,.45); border: 1px solid rgba(255,255,255,.12); border-radius: 14px; padding: 26px 14px;
  text-align: center; transition: border-color .25s, transform .25s; }
.card:hover { border-color: rgba(241,220,148,.6); transform: translateY(-3px); }
.card .e { font-size: 2rem; display: block; margin-bottom: 10px; }
.card .t { color: #f1dc94; font-weight: 700; font-size: .98rem; }
.card .p { color: #ff9d6c; font-weight: 700; margin-top: 6px; }
.info { max-width: 1000px; margin: 0 auto; background: #eaf3ff; border-radius: 10px; padding: 16px 20px; color: #3b4a8a !important; }
.info * { color: #3b4a8a !important; }
.pagetitle { font-family: 'Cinzel', serif; color: #f1dc94; letter-spacing: .12em; font-size: 2rem; margin-bottom: .2rem; }
.btn { display: inline-block; background: #f1dc94; color: #1a1450 !important; font-weight: 700; padding: 10px 20px;
  border-radius: 99px; text-decoration: none; margin: 6px 8px 6px 0; }
.btn.alt { background: transparent; color: #f1dc94 !important; border: 1.5px solid #f1dc94; }
[data-testid="stForm"], [data-testid="stChatMessage"] { background: rgba(28,20,78,.45); border: 1px solid rgba(255,255,255,.12); border-radius: 14px; }
[data-testid="stFormSubmitButton"] button { background: #f1dc94; border: 0; border-radius: 99px; padding: 6px 22px; }
[data-testid="stFormSubmitButton"] button *, [data-testid="stFormSubmitButton"] button p { color: #1a1450 !important; font-weight: 700; }
@media (max-width: 800px) { .grid { grid-template-columns: repeat(2, 1fr); } .orb { transform: scale(.8); } }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

st.session_state.setdefault("sent", 0)
st.session_state.setdefault("chat", [("assistant", "Assalam o Alaikum! I'm the Baroon assistant. Ask me about products, prices, or booking an appointment with " + OWNER + ".")])


def wa_link(text: str) -> str:
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(text)


def buttons(msg: str, label: str = "Send on WhatsApp") -> None:
    st.markdown(
        f'<a class="btn" href="{wa_link(msg)}" target="_blank">{label}</a>'
        f'<a class="btn alt" href="tel:{PHONE}">Call {OWNER}</a>',
        unsafe_allow_html=True,
    )


def product_rows(kind=None):
    rows = [p for p in PRODUCTS if kind in (None, p[2])]
    return "\n".join(f"- **{n}** — {pr}" for n, pr, _, _ in rows) + f"\n\n*{NOTE}*"


def reply(text: str) -> str:
    t = text.lower()
    if re.search(r"\b(book|appointment|meeting|visit|slot)\b", t):
        return f"Open **📅 Book Appointment** in the sidebar, fill in your details, and I'll prepare a WhatsApp message for {OWNER}."
    if re.search(r"\b(query|question|complaint|feedback)\b", t):
        return "Open **📝 Send a Query** in the sidebar and I'll prepare your message for " + OWNER + "."
    if re.search(r"\b(contact|call|phone|number|whatsapp|address|location)\b", t):
        return f"You can reach {OWNER} on **0323 6467777** (call or WhatsApp). Website: baroon.pk."
    if re.search(r"umbrella|sunbrella|parasol|shade", t):
        return product_rows("umbrella")
    if re.search(r"sofa|sectional|rattan|wicker|couch|set", t):
        return product_rows("sofa")
    if re.search(r"table|coffee", t):
        return product_rows("table")
    if re.search(r"product|price|cost|rate|catalog|range|furniture|qeemat|kitne", t):
        return product_rows()
    if re.search(r"why|quality|durab|style|about|baroon", t):
        return "Baroon builds outdoor furniture on three promises: **quality, durability and style**, so your outdoor space is as inviting and comfortable as it is beautiful.\n\n*Nature is not a place to visit. It is home.*"
    if re.search(r"cafe|restaurant|hotel|garden|patio|home", t):
        return "Baroon pieces suit gardens, patios, cafes, restaurants and hotels. Our Sunbrella is listed for restaurant, cafe and hotel use."
    if re.search(r"\b(hi|hello|hey|salam|assalam)\b", t):
        return "Hello! I can show products and prices, book an appointment, or take a query."
    return "I don't have that detail, and I'd rather not guess. Use **📝 Send a Query** and I'll pass it to " + OWNER + "."


# ---------------- sidebar ----------------
with st.sidebar:
    st.markdown('<div class="brand">🌿 Baroon AI</div><div class="tag">Your all-in-one outdoor furniture companion</div><hr>', unsafe_allow_html=True)
    page = st.radio("Navigate", ["🏠 Home", "🛋️ Products & Prices", "📅 Book Appointment", "📝 Send a Query", "💬 Ask Baroon", "📞 Contact"], key="nav")
    st.markdown("<hr>", unsafe_allow_html=True)
    st.metric("Requests Prepared", st.session_state.sent)

# ---------------- pages ----------------
if page.endswith("Home"):
    st.markdown('<div class="title">BAROON</div><div class="sub">Quality. Durability. Style.</div>', unsafe_allow_html=True)
    st.markdown('<div class="orbwrap"><div class="orb"><i></i><i></i><i></i><div class="core">🤖</div></div></div>', unsafe_allow_html=True)
    st.markdown('<div class="status"><b>●</b> Baroon Assistant — Online</div>', unsafe_allow_html=True)
    cards = [("🛋️", "Browse Products"), ("🌳", "Garden & Patio Sofas"), ("⛱️", "Umbrellas & Shade"), ("🏨", "Cafe, Restaurant & Hotel"),
             ("📅", "Book an Appointment"), ("📝", "Send a Query"), ("💬", "Chat with the Assistant"), ("📞", "Talk to " + OWNER)]
    st.markdown('<div class="grid">' + "".join(f'<div class="card"><span class="e">{e}</span><div class="t">{t}</div></div>' for e, t in cards) + "</div>", unsafe_allow_html=True)
    st.markdown('<div class="info">👉 Use the sidebar to browse products, book an appointment, send a query, or chat with the assistant.</div>', unsafe_allow_html=True)

elif page.endswith("Prices"):
    st.markdown('<div class="pagetitle">PRODUCTS & PRICES</div>', unsafe_allow_html=True)
    f = st.radio("Show", ["All", "Sofas", "Umbrellas", "Tables"], horizontal=True, label_visibility="collapsed")
    kind = {"All": None, "Sofas": "sofa", "Umbrellas": "umbrella", "Tables": "table"}[f]
    rows = [p for p in PRODUCTS if kind in (None, p[2])]
    st.markdown('<div class="grid" style="grid-template-columns:repeat(3,1fr);max-width:1100px">' + "".join(
        f'<div class="card"><span class="e">{e}</span><div class="t">{n}</div><div class="p">{pr}</div></div>' for n, pr, _, e in rows) + "</div>", unsafe_allow_html=True)
    st.caption(NOTE)

elif page.endswith("Appointment"):
    st.markdown('<div class="pagetitle">BOOK AN APPOINTMENT</div>', unsafe_allow_html=True)
    st.write(f"Send a request to {OWNER}. It is confirmed only when he replies.")
    with st.form("appt"):
        c1, c2 = st.columns(2)
        name = c1.text_input("Your name")
        phone = c2.text_input("Phone number")
        space = c1.selectbox("Space", ["Home garden", "Patio / terrace", "Cafe", "Restaurant", "Hotel", "Other"])
        day = c2.date_input("Preferred day", min_value=date.today(), value=date.today() + timedelta(days=1))
        slot = c1.selectbox("Preferred time", ["Morning", "Afternoon", "Evening"])
        note = c2.text_input("Notes (optional)")
        ok = st.form_submit_button("Prepare request")
    if ok:
        if not name.strip() or len(re.sub(r"\D", "", phone)) < 10:
            st.error("Please enter your name and a full phone number.")
        else:
            st.session_state.sent += 1
            msg = f"Hello {OWNER}, I'd like an appointment with Baroon.\nName: {name}\nPhone: {phone}\nSpace: {space}\nDay: {day:%A, %d %B %Y}\nTime: {slot}" + (f"\nNotes: {note}" if note else "")
            st.success("Your request is ready. Tap send to deliver it.")
            st.code(msg, language=None)
            buttons(msg)

elif page.endswith("Query"):
    st.markdown('<div class="pagetitle">SEND A QUERY</div>', unsafe_allow_html=True)
    with st.form("query"):
        name = st.text_input("Your name")
        phone = st.text_input("Phone (optional)")
        q = st.text_area("Your question or message", height=140)
        ok = st.form_submit_button("Prepare message")
    if ok:
        if not name.strip() or not q.strip():
            st.error("Please enter your name and your message.")
        else:
            st.session_state.sent += 1
            msg = f"Hello {OWNER}, I have a query for Baroon.\nName: {name}" + (f"\nPhone: {phone}" if phone else "") + f"\nQuery: {q}"
            st.success("Your query is ready. Tap send to deliver it.")
            buttons(msg)

elif page.endswith("Baroon"):
    st.markdown('<div class="pagetitle">ASK BAROON</div>', unsafe_allow_html=True)
    for role, text in st.session_state.chat:
        with st.chat_message(role):
            st.markdown(text)
    if prompt := st.chat_input("Ask about products, prices, appointments…"):
        st.session_state.chat.append(("user", prompt))
        st.session_state.chat.append(("assistant", reply(prompt)))
        st.rerun()

else:
    st.markdown('<div class="pagetitle">CONTACT</div>', unsafe_allow_html=True)
    st.markdown(f"**{OWNER}**  \n📞 0323 6467777 (call or WhatsApp)  \n🌐 [baroon.pk]({SITE})")
    buttons("Hello Baroon, I have a question.", "WhatsApp")
