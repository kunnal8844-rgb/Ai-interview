"""Streamlit screens for the Hunter Interview app."""

import html
import time

import streamlit as st
import streamlit.components.v1 as components

from ai_helpers import make_questions, score_interview
from avatar import create_interviewer, get_conversation_text, get_minutes_left
from auth import render_login, render_signup
from utils import clean_one_line, read_resume
from landing import render_landing

st.set_page_config(page_title="Hunter Interview", layout="wide")

st.markdown(
    """
    <style>
    @keyframes hunterRgbFlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .hunter-rgb-brand {
        font-size: 1.35rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        background: linear-gradient(90deg, #64748b, #ef4444, #a855f7, #22c55e, #38bdf8, #64748b);
        background-size: 250% 250%;
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
        animation: hunterRgbFlow 6s ease infinite;
        filter: drop-shadow(0 0 8px rgba(168, 85, 247, 0.22));
    }

    .hunter-brand-h {
        color: #ff2a2a;
        -webkit-text-fill-color: #ff2a2a;
        text-shadow: 0 0 8px rgba(255, 42, 42, 0.45), 0 0 18px rgba(239, 68, 68, 0.24);
    }

    .hunter-rgb-card {
        position: relative;
        border-radius: 16px;
        background: #ffffff;
        border: 1px solid rgba(15, 23, 42, 0.08);
        box-shadow:
            0 0 0 1px rgba(56, 189, 248, 0.25),
            0 10px 30px -10px rgba(168, 85, 247, 0.22);
    }

    .hunter-rgb-btn {
        background: linear-gradient(110deg, #db374f, #7c3aed 52%, #2563eb) !important;
        background-size: 220% 220% !important;
        animation: hunterRgbFlow 6s ease infinite !important;
        color: #ffffff !important;
        border: none !important;
    }

    @media (prefers-reduced-motion: reduce) {
        .hunter-rgb-brand, .hunter-rgb-btn { animation: none !important; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

view = st.query_params.get("view")
if view == "login":
    render_login()
    st.stop()
if view == "signup":
    render_signup()
    st.stop()
if view != "interview":
    render_landing()
    st.stop()
if (
    st.query_params.get("demo") != "1"
    and not st.session_state.get("authenticated_email")
):
    render_login()
    st.stop()

PRIYA_AVATAR = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96">
<defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1">
<stop stop-color="#7c3aed"/><stop offset="1" stop-color="#5b21b6"/></linearGradient></defs>
<circle cx="48" cy="48" r="48" fill="url(#pg)"/>
<text x="48" y="62" text-anchor="middle" font-family="Manrope, Arial, sans-serif" font-size="42"
      font-weight="800" fill="#fff">P</text>
</svg>"""
USER_AVATAR = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96">
<circle cx="48" cy="48" r="48" fill="#f5f3ff"/>
<circle cx="48" cy="34" r="14" fill="none" stroke="#6d28d9" stroke-width="5"/>
<path d="M20 82c2-16 13-25 28-25s26 9 28 25" fill="none"
      stroke="#6d28d9" stroke-width="5" stroke-linecap="round"/>
</svg>"""


def apply_dashboard_styles():
    # One product, one look: purple, navy, and slate with Manrope typography,
    # with the interview framed as a single centred chat card.
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
        :root { --purple: #6d28d9; --purple-dark: #5b21b6; --purple-bright: #7c3aed;
                --purple-soft: #f5f3ff; --purple-tint: #ede9fe; --purple-border: #c4b5fd;
                --navy: #0f172a; --navy-mid: #1e293b; --navy-indigo: #1e1b4b;
                --slate: #475569; --slate-muted: #64748b; --line: #cbd5e1;
                --line-soft: #e2e8f0; --soft: #f8fafc; --card-w: 600px; --gutter: 28px; }
        html, body, [class*="st-"], button, input, textarea { font-family: "Manrope", Arial, sans-serif; }
        [data-testid="stIconMaterial"], span[class*="material-symbols"], .material-symbols-rounded { font-family: "Material Symbols Rounded" !important; }
        [data-testid="stAppViewContainer"] {
            color: var(--navy);
            background:
                radial-gradient(840px 440px at 50% -8%, rgba(124,58,237,.16) 0%, rgba(124,58,237,0) 70%),
                linear-gradient(180deg, #f1f5f9 0%, #e2e8f0 100%);
        }
        [data-testid="stSidebar"] { display: none; }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stToolbar"], [data-testid="stStatusWidget"], [data-testid="stDecoration"], [data-testid="stAppDeployButton"] { display: none !important; }
        [data-testid="stMainBlockContainer"] {
            position: relative; max-width: var(--card-w); margin: var(--gutter) auto 0;
            min-height: calc(100vh - var(--gutter) - 112px); padding: 0 22px 1.2rem;
            border-radius: 20px 20px 0 0; background: #fff;
            border: 1px solid var(--line); border-bottom: 0;
            box-shadow: 0 24px 60px -20px rgba(15, 23, 42, .14), 0 4px 12px rgba(15, 23, 42, .04),
                        0 0 0 1px rgba(56,189,248,.06), 0 4px 12px rgba(34,197,94,.04), 0 8px 24px rgba(168,85,247,.05);
        }
        [data-testid="stMainBlockContainer"] > div > [data-testid="stVerticalBlock"] { gap: .6rem; }
        .st-key-cardhead { position: sticky; top: 0; z-index: 5; margin: 0 -22px 14px !important; padding: 22px 22px 22px !important; min-height: 88px !important; box-sizing: border-box; }
        .st-key-cardhead > div { padding: 0 !important; margin: 0 !important; }
        .st-key-cardhead::before { content: ""; position: absolute; z-index: -1; top: 0; bottom: 0; left: 0; width: calc(100% + 44px);
                                   background: linear-gradient(135deg, var(--navy) 0%, var(--navy-indigo) 100%);
                                   border-bottom: 1px solid rgba(167,139,250,.28); border-radius: 20px 20px 0 0;
                                   box-shadow: inset 0 -1px 0 rgba(56,189,248,.16), 0 3px 14px rgba(168,85,247,.08); }
        .st-key-cardhead [data-testid="stMarkdownContainer"] > div, .st-key-cardhead .card-head { margin: 0; }
        .st-key-cardhead [data-testid="stMarkdownContainer"] p { margin: 0; }
        .st-key-cardhead [data-testid="stVerticalBlock"] { gap: .45rem; }
        [data-testid="stMain"] .st-key-cardhead button { min-height: 32px; font-size: 12.5px; border-radius: 9px;
            background: rgba(255,255,255,.10); border: 1px solid rgba(203,213,225,.28); color: #f8fafc; }
        [data-testid="stMain"] .st-key-cardhead button p { color: #f8fafc; }
        [data-testid="stMain"] .st-key-cardhead button:hover { background: rgba(124,58,237,.45); border-color: var(--purple-border); color: #fff; box-shadow: none; }
        [data-testid="stMain"] .st-key-cardhead button:hover p { color: #fff; }
        .card-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
        .msg { display: flex; align-items: flex-end; gap: 10px; margin: 2px 0; }
        .msg.me { flex-direction: row-reverse; }
        .av { display: grid; flex: 0 0 34px; width: 34px; height: 34px; place-items: center; border-radius: 50%;
              color: #fff; font-size: 15px; font-weight: 800; background: linear-gradient(135deg, var(--purple-bright), var(--purple-dark));
              box-shadow: 0 6px 14px rgba(109,40,217,.30); }
        .av.user { background: var(--purple-soft); border: 1px solid var(--purple-border); box-shadow: none; }
        .av.user svg { width: 18px; height: 18px; }
        .bubble { max-width: 82%; padding: 10px 14px 11px; border-radius: 16px; border-bottom-left-radius: 5px;
                  background: var(--soft); border: 1px solid var(--line-soft); color: var(--navy); font-size: 14.5px; line-height: 1.55; }
        .msg.me .bubble { border-radius: 16px; border-bottom-right-radius: 5px; color: #fff; font-weight: 600; border: 0;
                  background: linear-gradient(135deg, var(--purple-bright) 0%, var(--purple) 100%);
                  box-shadow: 0 8px 16px -4px rgba(109,40,217,.45), inset 0 1px 1px rgba(255,255,255,.25); }
        .bubble .who { margin-bottom: 4px; }
        .bubble.wait { padding: 12px 14px; }
        .brand { display: flex; align-items: center; gap: 11px; }
        .brand-mark { display: grid; width: 36px; height: 36px; place-items: center; border-radius: 10px;
                      background: linear-gradient(135deg, #ef4444, var(--purple-bright) 52%, #2563eb);
                      box-shadow: 0 8px 20px rgba(124,58,237,.25), 0 0 14px rgba(239,68,68,.12); }
        .brand-mark svg { width: 20px; height: 20px; }
        .brand strong { display: block; font-size: 15px; font-weight: 800; letter-spacing: -.01em; line-height: 1.15; }
        .brand small { display: flex; align-items: center; gap: 6px; margin-top: 3px; color: #cbd5e1;
                       font-size: 10px; font-weight: 800; letter-spacing: .08em; }
        .brand small i { width: 7px; height: 7px; border-radius: 50%; background: #22c55e; box-shadow: 0 0 0 3px rgba(34,197,94,.25); }
        .chip { display: inline-flex; align-items: center; gap: 8px; height: 34px; padding: 0 12px 0 7px;
                border: 1px solid rgba(167,139,250,.38); border-radius: 999px; background: rgba(255,255,255,.08);
                color: #f8fafc; font-size: 12px; font-weight: 700; white-space: nowrap; max-width: 240px; overflow: hidden; text-overflow: ellipsis; }
        .chip span { display: grid; width: 22px; height: 22px; place-items: center; border-radius: 50%; background: rgba(124,58,237,.35); flex: 0 0 22px; }
        .chip svg { width: 12px; height: 12px; }
        .intro { margin: 6px 0 2px; color: var(--slate); font-size: 14px; line-height: 1.6; }
        .minutes { display: inline-flex; align-items: center; gap: 7px; margin: 2px 0 10px; padding: 6px 11px;
                   border: 1px solid var(--purple-border); border-radius: 999px; background: var(--purple-soft);
                   color: var(--slate); font-size: 11.5px; font-weight: 700; }
        .minutes b { color: var(--navy); font-weight: 800; } .minutes svg { width: 13px; height: 13px; }
        [data-testid="stMain"] p, [data-testid="stMain"] li, [data-testid="stMain"] label, [data-testid="stMain"] h1,
        [data-testid="stMain"] h2, [data-testid="stMain"] h3, [data-testid="stMain"] [data-testid="stWidgetLabel"],
        [data-testid="stMain"] [data-testid="stMarkdownContainer"] { color: var(--navy); }
        [data-testid="stMain"] h1 { font-size: 24px; font-weight: 800; letter-spacing: -.5px; padding: 0; }
        [data-testid="stCaptionContainer"], [data-testid="stMain"] [data-testid="stCaptionContainer"] p { color: var(--slate); }
        [data-testid="stHorizontalBlock"] { align-items: center; }

        [data-testid="stChatMessage"] { margin: 0; padding: 0; gap: 10px; background: transparent; border: 0; box-shadow: none; }
        [data-testid="stChatMessage"] img { width: 2.15rem; height: 2.15rem; border-radius: 50%; object-fit: cover;
                                             border: 2px solid #fff; box-shadow: 0 0 0 1px var(--line), 0 6px 14px rgba(15,23,42,.08); }
        [data-testid="stChatMessageContent"] { padding: 11px 15px; max-width: 86%; border-radius: 16px; border-top-left-radius: 5px;
            background: var(--soft); border: 1px solid var(--line-soft); }
        [data-testid="stChatMessage"] p { color: var(--navy); font-size: 14.5px; line-height: 1.55; margin: 0; }
        .who { display: block; margin: 0 0 3px; color: var(--purple); font-size: 10px; font-weight: 800; letter-spacing: .09em; }
        [class*="st-key-umsg"] [data-testid="stChatMessage"] { flex-direction: row-reverse; }
        [class*="st-key-umsg"] [data-testid="stChatMessageContent"] { border-radius: 16px; border-bottom-right-radius: 5px;
            background: linear-gradient(135deg, var(--purple-bright) 0%, var(--purple) 100%); border: 0;
            box-shadow: 0 8px 16px -4px rgba(109,40,217,.45), inset 0 1px 1px rgba(255,255,255,.25); }
        [class*="st-key-umsg"] [data-testid="stChatMessage"] p { color: #fff; font-weight: 600; }
        .typing { display: inline-flex; align-items: center; gap: 4px; height: 20px; }
        .typing i { width: 6px; height: 6px; border-radius: 50%; background: var(--purple-bright); animation: pulse 1.4s ease-in-out infinite; }
        .typing i:nth-child(2) { animation-delay: .2s; } .typing i:nth-child(3) { animation-delay: .4s; }
        @keyframes pulse { 0%, 100% { opacity: .3; transform: scale(.85); } 50% { opacity: 1; transform: scale(1); } }

        [data-testid="stBottom"], [data-testid="stBottom"] > div { background: transparent; }
        [data-testid="stBottom"] { padding-bottom: var(--gutter); }
        [data-testid="stBottomBlockContainer"] { max-width: var(--card-w); margin: 0 auto; padding: 6px 18px 18px;
            background: #fff; border: 1px solid var(--line); border-top: 0; border-radius: 0 0 20px 20px;
            box-shadow: 0 30px 60px -24px rgba(15,23,42,.22); }
        [data-testid="stChatInput"] { border: 1px solid var(--line); border-radius: 14px; background: var(--soft); box-shadow: none; }
        [data-testid="stChatInput"]:focus-within { border-color: var(--purple-bright); background: #fff; box-shadow: 0 0 0 3px rgba(109,40,217,.14); }
        [data-testid="stChatInput"] textarea { color: var(--navy); background: transparent; }
        [data-testid="stChatInput"] textarea::placeholder { color: var(--slate-muted); }
        [data-testid="stChatInput"] button { color: #fff; background: var(--purple); border-radius: 10px; }
        [data-testid="stChatInput"] button:hover { background: var(--purple-dark); }
        [data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea { color: var(--navy); background: #fff; border-color: var(--line); }
        [data-testid="stTextInput"] input:focus, [data-testid="stTextArea"] textarea:focus { border-color: var(--purple-bright); box-shadow: 0 0 0 3px rgba(109,40,217,.12); }

        [data-testid="stMain"] button { min-height: 38px; border-radius: 10px; border: 1px solid var(--line);
            color: var(--navy); background: #fff; font-weight: 700; font-size: 13px;
            transition: border-color .18s ease, box-shadow .18s ease, transform .18s ease, color .18s ease, background .18s ease; }
        [data-testid="stMain"] button:hover { border-color: var(--purple-border); box-shadow: 0 8px 18px rgba(15,23,42,.07); color: var(--purple-dark); transform: translateY(-1px); }
        [data-testid="stMain"] button:hover p { color: var(--purple-dark); }
        [data-testid="stMain"] button[kind="primary"] { border-color: var(--purple); color: #fff;
            background: linear-gradient(110deg, #db374f, var(--purple-bright) 52%, #2563eb);
            box-shadow: 0 8px 20px rgba(109,40,217,.18), 0 3px 12px rgba(239,68,68,.10); }
        [data-testid="stMain"] button[kind="primary"] p { color: #fff; }
        [data-testid="stMain"] button[kind="primary"]:hover { border-color: var(--purple-dark);
            background: linear-gradient(110deg, #c92f49, var(--purple) 52%, #1d4ed8); color: #fff; }
        [data-testid="stMain"] button[kind="primary"]:hover p { color: #fff; }
        [data-testid="stFileUploader"] section { border: 1.5px dashed var(--purple-border); border-radius: 14px; background: var(--purple-soft); padding: 1rem; }
        [data-testid="stMetric"], [data-testid="stExpander"] { border: 1px solid var(--line-soft); border-radius: 12px; background: #fff; }
        [data-testid="stFileUploader"] { margin-top: 18px; }
        .st-key-resume_continue { margin-top: 6px; }
        .st-key-choose { margin-top: 18px; }
        .st-key-choose [data-testid="stHorizontalBlock"] { gap: 16px; }
        [data-testid="stFileUploader"] section * { color: var(--navy); }
        [data-testid="stFileUploader"] section small, [data-testid="stFileUploader"] section span { color: var(--slate); }
        [data-testid="stFileUploader"] section button { background: #fff; }
        [data-testid="stMain"] [data-testid="stWidgetLabel"] p { font-weight: 700; font-size: 13px; }
        [data-testid="stAlert"] { border: 1px solid var(--purple-border); border-radius: 12px; background: var(--purple-soft); color: var(--navy); }
        [data-testid="stAlert"] * { color: var(--navy); }
        [data-testid="stMetric"] { padding: 14px 16px; border: 1px solid var(--purple-border); border-top: 3px solid var(--purple); border-radius: 14px; background: var(--purple-soft); }
        [data-testid="stMetricLabel"] p { color: var(--slate); font-size: 12px; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; }
        [data-testid="stMetricValue"] { color: var(--purple-dark); font-weight: 800; letter-spacing: -.5px; }
        [data-testid="stExpander"], [data-testid="stExpander"] details { border: 1px solid var(--line) !important; border-radius: 14px; background: #fff; }
        [data-testid="stExpander"] summary { padding: .7rem 1rem; font-weight: 700; }
        [data-testid="stExpander"] summary:hover { color: var(--purple-dark); }
        [data-testid="stMain"] h2, [data-testid="stMain"] h3 { font-size: 16px; font-weight: 800; letter-spacing: -.2px; margin-top: .4rem; padding: 0; }
        [data-testid="stMain"] [data-testid="stTextArea"] textarea { border-radius: 12px; font-size: 14px; }
        [data-testid="stMain"] [data-testid="stSpinner"] { color: var(--slate); }
        [data-testid="stLinkButton"] a { border-radius: 10px; border: 1px solid var(--line); color: var(--navy); font-weight: 700; background: #fff; }
        [data-testid="stLinkButton"] a:hover { border-color: var(--purple-border); color: var(--purple-dark); }
        .stHorizontalBlock [data-testid="stCaptionContainer"] { line-height: 1.45; }
        @media (max-width: 640px) {
            :root { --gutter: 0px; }
            [data-testid="stMainBlockContainer"] { max-width: 100%; height: 100vh; border-radius: 0; border: 0; }
            [data-testid="stBottomBlockContainer"] { padding-bottom: 14px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    if st.session_state.get("step") in ("video", "text", "scorecard"):
        st.markdown("<style>:root { --card-w: 960px; }</style>", unsafe_allow_html=True)


def clear_session():
    # Return every saved value to a fresh Screen 1 state.
    account_email = st.session_state.get("authenticated_email")
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    if account_email:
        st.session_state.authenticated_email = account_email
    st.session_state.step = "name"
    st.session_state.chat = [
        {
            "who": "assistant",
            "text": "Hi! What's your name?",
            "typing_pending": True,
        }
    ]
    st.session_state.minutes_left = None
    st.session_state.minutes_checked = False


def initialise_session():
    # Fill session defaults only when this browser tab is first opened.
    if "step" not in st.session_state:
        clear_session()


def show_topbar():
    # Card header: brand on the left, account chip on the right, actions in the same strip.
    account_email = st.session_state.get("authenticated_email")
    with st.container(key="cardhead"):
        st.markdown(
            f"""
            <div class="card-head">
                <div class="brand">
                    <span class="brand-mark">
                        <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                            <path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/>
                            <path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/>
                            <circle cx="12" cy="12" r="2" fill="white"/>
                        </svg>
                    </span>
                    <span><strong class="hunter-rgb-brand"><span class="hunter-brand-h">H</span>unter Interview</strong><small><i></i>PRIYA IS ONLINE</small></span>
                </div>
                <div class="chip"><span>
                    <svg viewBox="0 0 24 24" fill="none" stroke="#c4b5fd" stroke-width="2" stroke-linecap="round">
                        <circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/></svg></span>{account_email or "Guest demo"}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        actions = []
        if st.session_state.get("step") != "name":
            actions.append(("Start over", "topbar_start_over", False))
        if account_email:
            actions.append(("Log out", "topbar_logout", True))
        if actions:
            widths = [3.9 - 1.1 * (len(actions) - 1)] + [1] * len(actions)
            cols = st.columns(widths)
            for col, (label, key, is_logout) in zip(cols[1:], actions):
                with col:
                    if st.button(label, use_container_width=True, key=key):
                        clear_session()
                        if is_logout:
                            st.session_state.pop("authenticated_email", None)
                            st.query_params.clear()
                            st.query_params["view"] = "login"
                        st.rerun()


def show_hero():
    # Short intro line inside the card.
    st.markdown(
        '<p class="intro">Practise a real interview with an AI video interviewer. It takes about 5 minutes.</p>',
        unsafe_allow_html=True,
    )


USER_ICON = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="#6d28d9" stroke-width="2" stroke-linecap="round">'
    '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/></svg>'
)


def priya_html(body):
    # One Priya bubble: monogram avatar, name line, then the message body.
    return (
        '<div class="msg ai"><div class="av">P</div><div class="bubble">'
        '<span class="who">PRIYA · HUNTER INTERVIEW</span>' + body + "</div></div>"
    )


def user_html(text):
    # One user bubble on the right with the user icon.
    return (
        '<div class="msg me"><div class="av user">' + USER_ICON + "</div>"
        '<div class="bubble">' + html.escape(text) + "</div></div>"
    )


def show_priya_message(text, animate=True):
    # Show typing dots for a moment before a newly sent message.
    slot = st.empty()
    if animate:
        slot.markdown(
            priya_html('<span class="typing"><i></i><i></i><i></i></span>'),
            unsafe_allow_html=True,
        )
        time.sleep(1.4)
    slot.markdown(priya_html(html.escape(text)), unsafe_allow_html=True)


def check_free_minutes():
    # Check Beyond Presence once and keep the result for this session.
    if not st.session_state.get("minutes_checked", False):
        with st.spinner("Checking free avatar minutes..."):
            st.session_state.minutes_left = get_minutes_left()
        st.session_state.minutes_checked = True


def show_minutes():
    # Show a number, unknown, or the low-minutes warning.
    minutes = st.session_state.get("minutes_left")
    shown = int(minutes) if isinstance(minutes, (int, float)) else "unknown"
    st.markdown(
        f"""
        <div class="minutes"><svg viewBox="0 0 24 24" fill="none" stroke="#6d28d9" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>
        Free avatar minutes left this month: <b>{shown}</b></div>
        """,
        unsafe_allow_html=True,
    )
    if isinstance(minutes, (int, float)) and int(minutes) < 2:
        st.warning(
            "The free avatar minutes for this month are used up. "
            "You can still practise in Text mode."
        )


def show_chat():
    # Display chat history in the order it was added.
    for message in st.session_state.chat:
        if message["who"] == "assistant":
            animate = message.pop("typing_pending", False)
            show_priya_message(message["text"], animate=animate)
        elif message["who"] == "user":
            st.markdown(user_html(message["text"]), unsafe_allow_html=True)
        else:
            st.chat_message(message["who"]).write(message["text"])


def show_name_screen():
    # Collect the user's name and begin the interview.
    show_hero()
    check_free_minutes()
    show_minutes()
    show_chat()
    submitted = st.chat_input("Type your name and press Enter")
    if submitted is not None:
        if not submitted.strip():
            st.error("Please type your name so I know what to call you.")
            return
        st.session_state.name = clean_one_line(submitted, 40)
        st.session_state.chat.append({"who": "user", "text": st.session_state.name})
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": (
                    f"Nice to meet you, {st.session_state.name}! "
                    "Which role are you applying for?"
                ),
                "typing_pending": True,
            }
        )
        st.session_state.step = "role"
        st.rerun()


def show_role_screen():
    # Collect the role while keeping earlier chat messages visible.
    show_hero()
    show_minutes()
    show_chat()
    st.caption("For example: AI Engineer, Software Developer")
    submitted = st.chat_input("Type the role, for example AI Engineer")
    if submitted is not None:
        if not submitted.strip():
            st.error("Please type the role you are applying for.")
            return
        st.session_state.role = clean_one_line(submitted, 60)
        st.session_state.chat.append({"who": "user", "text": st.session_state.role})
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": "Great. Please upload your resume as a PDF.",
                "typing_pending": True,
            }
        )
        st.session_state.step = "resume"
        st.rerun()


def _generate_questions_and_continue():
    # Ask Groq to write 3 questions using the saved resume text, storing errors for retry.
    try:
        with st.spinner("Writing your interview questions..."):
            questions = make_questions(
                st.session_state.role, st.session_state.resume_text
            )
    except Exception as error:
        st.session_state.questions_error = str(error)
        return
    st.session_state.pop("questions_error", None)
    st.session_state.questions = questions
    st.session_state.chat.append(
        {
            "who": "assistant",
            "text": f"Your 3 questions are ready, {st.session_state.name}.",
        }
    )
    st.session_state.chat.append(
        {
            "who": "assistant",
            "text": "How would you like to take the interview?",
            "typing_pending": True,
        }
    )
    st.session_state.step = "choose"
    st.rerun()


def show_resume_screen():
    # Read the PDF and ask Groq to prepare three questions.
    show_hero()
    show_minutes()
    show_chat()
    uploaded = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)",
        type=["pdf"],
    )
    if st.button("Continue", disabled=uploaded is None, key="resume_continue"):
        st.session_state.pop("questions_error", None)
        try:
            with st.spinner("Reading your resume..."):
                resume_text = read_resume(uploaded)
            st.session_state.resume_text = resume_text
        except Exception as error:
            st.error(str(error))
            return
        _generate_questions_and_continue()
    if st.session_state.get("questions_error"):
        st.error(st.session_state.questions_error)
        if st.button("Try again", key="try_questions"):
            _generate_questions_and_continue()
    st.caption(
        "Your resume text is sent to an AI service to write your questions. "
        "This app does not store it anywhere."
    )


def show_choose_screen():
    # Let the user choose the video or text interview mode.
    show_chat()
    choose = st.container(key="choose")
    with choose:
        left, right = st.columns(2)
    minutes = st.session_state.get("minutes_left")
    blocked = isinstance(minutes, (int, float)) and int(minutes) < 2
    with left:
        video_clicked = st.button(
            "Start video interview",
            type="primary",
            disabled=blocked,
            use_container_width=True,
        )
        st.caption(
            "Uses up to 2 free avatar minutes. "
            "Allow your microphone when the browser asks."
        )
        if blocked:
            st.warning(
                "The free avatar minutes for this month are used up. "
                "You can still practise in Text mode."
            )
    with right:
        text_clicked = st.button(
            "Use text mode",
            use_container_width=True,
        )
        st.caption("Same 3 questions, but you type your answers.")
    if video_clicked:
        try:
            with st.spinner("Getting your video interviewer ready..."):
                agent_id = create_interviewer(
                    st.session_state.name,
                    st.session_state.role,
                    st.session_state.questions,
                )
        except Exception as error:
            st.error(str(error))
            return
        st.session_state.agent_id = agent_id
        st.session_state.mode = "video"
        st.session_state.step = "video"
        st.rerun()
    if text_clicked:
        st.session_state.mode = "text"
        st.session_state.step = "text"
        st.rerun()


def show_video_screen():
    # Embed the selected interviewer and offer a direct link.
    st.title(f"Your interview, {st.session_state.name}")
    st.write(
        "Allow your microphone when your browser asks. "
        "The interviewer will greet you and ask 3 short questions, one at a time. "
        "Speak your answer, then wait for the next question. "
        "The interview lasts about 90 seconds and ends by itself after at most 2 minutes."
    )
    agent_id = st.session_state.agent_id
    html = (
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; border-radius:12px;"></iframe>'
    )
    components.html(html, height=620)
    st.link_button(
        "Video not showing? Open it in a new tab",
        f"https://bey.chat/{agent_id}",
    )
    if st.button("I finished the interview", type="primary"):
        st.session_state.step = "scoring"
        st.rerun()


def show_text_screen():
    # Collect each answer in a text box.
    st.title(f"Text interview for {st.session_state.role}")
    st.write("Answer each question in a few sentences.")
    answers = []
    for index, question in enumerate(st.session_state.questions):
        st.markdown(f"**Question {index + 1} of 3: {question}**")
        answers.append(
            st.text_area(
                f"Answer {index + 1}",
                height=150,
                placeholder="Type your answer here",
                label_visibility="collapsed",
                key=f"text_answer_{index}",
            )
        )
    if st.button("Submit my answers", type="primary"):
        if not any(answer.strip() for answer in answers):
            st.error("Please answer at least one question before submitting.")
            return
        st.session_state.answers = [answer.strip() for answer in answers]
        st.session_state.step = "scoring"
        st.rerun()


def build_text_conversation():
    # Convert text answers into the format sent to the Groq scorer.
    lines = []
    for index, (question, answer) in enumerate(
        zip(st.session_state.questions, st.session_state.answers)
    ):
        lines.append(f"Question {index + 1}: {question}")
        lines.append(f"Answer {index + 1}: {answer}")
    return "\n".join(lines)


def show_scoring_screen():
    # Fetch a video transcript when needed, then score both modes.
    if st.session_state.mode == "video":
        try:
            with st.spinner("Collecting what was said in your interview..."):
                conversation = get_conversation_text(st.session_state.agent_id)
            st.session_state.conversation_text = conversation
        except Exception as error:
            st.error(str(error))
            left, right = st.columns(2)
            with left:
                if "I didn't hear" in str(error):
                    if st.button("Try the video interview again"):
                        st.session_state.step = "choose"
                        st.rerun()
                else:
                    if st.button("Try again"):
                        st.rerun()
            with right:
                if st.button("Use text mode"):
                    st.session_state.mode = "text"
                    st.session_state.answers = ["", "", ""]
                    st.session_state.step = "text"
                    st.rerun()
            return
    else:
        conversation = build_text_conversation()
    try:
        with st.spinner("Scoring your answers..."):
            result = score_interview(
                st.session_state.role,
                st.session_state.resume_text,
                st.session_state.questions,
                conversation,
            )
    except Exception as error:
        st.error(str(error))
        if st.button("Try again", key="try_scoring"):
            st.rerun()
        return
    st.session_state.result = result
    st.session_state.step = "scorecard"
    st.rerun()


def show_scorecard_screen():
    # Display the saved scorecard and offer a fresh interview.
    st.title("Your interview scorecard")
    st.write(f"{st.session_state.name} · {st.session_state.role}")
    result = st.session_state.result
    left, right = st.columns(2)
    with left:
        st.metric("Interview score", f"{result['interview_score']} / 100")
    with right:
        st.metric("Resume fit for this role", f"{result['resume_fit_percent']}%")
    st.subheader("How you did, question by question")
    for index, answer in enumerate(result["answers"]):
        title = f"Q{index + 1}: {answer['question']}  ·  {answer['score']}/10"
        with st.expander(title):
            st.write("What you said:")
            st.write(answer["summary"])
            st.write("What was missing:")
            if answer["missing"]:
                for missing in answer["missing"]:
                    st.write(f"- {missing}")
            else:
                st.write("Nothing important was missing.")
    st.subheader("Skills missing from your resume")
    for skill in result["missing_skills"]:
        st.write(f"- {skill}")
    st.subheader("One project to add to your resume")
    st.info(result["project_idea"])
    if st.button("Start a new interview", type="primary"):
        clear_session()
        st.rerun()


initialise_session()
apply_dashboard_styles()
show_topbar()

try:
    if st.session_state.step == "name":
        show_name_screen()
    elif st.session_state.step == "role":
        show_role_screen()
    elif st.session_state.step == "resume":
        show_resume_screen()
    elif st.session_state.step == "choose":
        show_choose_screen()
    elif st.session_state.step == "video":
        show_video_screen()
    elif st.session_state.step == "text":
        show_text_screen()
    elif st.session_state.step == "scoring":
        show_scoring_screen()
    elif st.session_state.step == "scorecard":
        show_scorecard_screen()
except Exception:
    st.error("Something went wrong. Please click Start over and try again.")
