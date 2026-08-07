PREMIUM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;450;500;600;700&display=swap');

/* ============================================================
   DESIGN TOKENS — enterprise-grade dark palette
   ============================================================ */
:root {
    --bg-base:        #0A0B0F;
    --bg-elev-1:      #111318;
    --bg-elev-2:      #16181F;
    --surface-glass:  rgba(20, 22, 29, 0.82);
    --surface-user:   rgba(99, 102, 241, 0.10);
    --surface-ai:     rgba(255, 255, 255, 0.025);

    --border-subtle:  rgba(255, 255, 255, 0.06);
    --border-strong:  rgba(255, 255, 255, 0.12);

    --text-primary:   #F4F5F7;
    --text-secondary: #A4ABB8;
    --text-tertiary:  #6B7280;

    --accent:         #6366F1;
    --accent-hover:   #7C7FF5;
    --accent-soft:    rgba(99, 102, 241, 0.14);
    --accent-ring:    rgba(99, 102, 241, 0.35);

    --shadow-sm: 0 1px 2px rgba(0,0,0,0.30);
    --shadow-md: 0 4px 12px rgba(0,0,0,0.35), 0 1px 3px rgba(0,0,0,0.30);
    --shadow-lg: 0 12px 32px rgba(0,0,0,0.45), 0 2px 8px rgba(0,0,0,0.30);

    --radius-sm: 10px;
    --radius-md: 14px;
    --radius-lg: 20px;

    --ease: cubic-bezier(0.4, 0, 0.2, 1);
}

/* ============================================================
   BASE TYPOGRAPHY
   ============================================================ */
html, body, [class*="css"], [data-testid="stAppViewContainer"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', sans-serif;
    color: var(--text-primary);
    -webkit-font-smoothing: antialiased;
    text-rendering: optimizeLegibility;
}

p, span, li, div { letter-spacing: -0.006em; }

/* ============================================================
   APP CANVAS — calm near-black with subtle depth glows
   ============================================================ */
.stApp {
    background:
        radial-gradient(900px 500px at 15% -8%, rgba(99, 102, 241, 0.10), transparent 60%),
        radial-gradient(1000px 600px at 100% 0%, rgba(56, 70, 140, 0.10), transparent 55%),
        var(--bg-base) !important;
    background-attachment: fixed !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
    backdrop-filter: blur(6px);
    -webkit-backdrop-filter: blur(6px);
}

[data-testid="stMainBlockContainer"] {
    background: transparent !important;
    padding-top: 3.5rem !important;
    max-width: 820px !important;
}

/* ============================================================
   SIDEBAR — glass panel with fine hairline border
   ============================================================ */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(17,19,24,0.72), rgba(10,11,15,0.72)) !important;
    backdrop-filter: blur(24px) saturate(140%) !important;
    -webkit-backdrop-filter: blur(24px) saturate(140%) !important;
    border-right: 1px solid var(--border-subtle) !important;
}
[data-testid="stSidebar"] > div { padding-top: 1.5rem; }
[data-testid="stSidebar"] * { color: var(--text-primary); }
[data-testid="stSidebar"] h3 {
    font-weight: 600 !important;
    letter-spacing: -0.02em !important;
    font-size: 0.75rem !important;
    text-transform: uppercase;
    color: var(--text-tertiary) !important;
    margin-bottom: 0.35rem !important;
}
[data-testid="stSidebar"] p { color: var(--text-secondary) !important; }

/* ============================================================
   HEADER / BRAND (rendered in layout.py)
   ============================================================ */
.ent-brand {
    display: flex; flex-direction: column; align-items: center;
    gap: 0.85rem; margin-bottom: 2.75rem;
}
.ent-mark {
    width: 46px; height: 46px; border-radius: 13px;
    display: grid; place-items: center;
    background: linear-gradient(145deg, var(--accent), #4338CA);
    box-shadow: var(--shadow-md), inset 0 1px 0 rgba(255,255,255,0.18);
    color: #fff; font-weight: 700; font-size: 1.25rem;
    letter-spacing: -0.04em;
}
.ent-title {
    font-size: 1.9rem; font-weight: 650; letter-spacing: -0.035em;
    margin: 0; line-height: 1;
    background: linear-gradient(180deg, #FFFFFF, #C7CBD6);
    -webkit-background-clip: text; background-clip: text;
    -webkit-text-fill-color: transparent;
}
.ent-subtitle {
    font-size: 0.83rem; font-weight: 450; letter-spacing: 0.01em;
    color: var(--text-tertiary); margin: 0.15rem 0 0;
    display: inline-flex; align-items: center; gap: 0.45rem;
}
.ent-dot {
    width: 6px; height: 6px; border-radius: 50%;
    background: #34D399; box-shadow: 0 0 8px rgba(52,211,153,0.7);
}

/* ============================================================
   CHAT MESSAGES — refined, bubble-free, differentiated
   ============================================================ */
[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
    padding: 0.5rem 0 !important;
    gap: 0.9rem !important;
    animation: msgIn 0.35s var(--ease);
}
@keyframes msgIn {
    from { opacity: 0; transform: translateY(6px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* message body container (the text column) */
[data-testid="stChatMessage"] [data-testid="stChatMessageContent"],
[data-testid="stChatMessage"] > div:last-child {
    border-radius: var(--radius-md) !important;
    padding: 0.85rem 1.15rem !important;
    line-height: 1.65 !important;
    font-weight: 400 !important;
    font-size: 0.95rem !important;
    border: 1px solid var(--border-subtle) !important;
    box-shadow: var(--shadow-sm) !important;
    transition: border-color 0.15s var(--ease), box-shadow 0.15s var(--ease);
}

/* readable body text — universal override, structure-independent.
   Forces EVERY text node inside a message to high-contrast light. */
[data-testid="stChatMessage"],
[data-testid="stChatMessage"] * {
    color: var(--text-primary) !important;
    -webkit-text-fill-color: var(--text-primary) !important;
    opacity: 1 !important;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] div {
    font-weight: 400 !important;
    font-size: 0.95rem !important;
    line-height: 1.65 !important;
}
[data-testid="stChatMessage"] li { margin: 0.35rem 0 !important; }
[data-testid="stChatMessage"] li::marker {
    color: var(--text-secondary) !important;
    -webkit-text-fill-color: var(--text-secondary) !important;
}
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] b {
    font-weight: 600 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
[data-testid="stChatMessage"] code {
    color: #E9D5FF !important;
    -webkit-text-fill-color: #E9D5FF !important;
    background: rgba(255,255,255,0.06) !important;
    padding: 0.1rem 0.35rem !important;
    border-radius: 6px !important;
    font-size: 0.88rem !important;
}

/* AI message tint */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) > div:last-child {
    background: var(--surface-ai) !important;
}
/* User message tint (accent-washed) */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) > div:last-child {
    background: var(--surface-user) !important;
    border-color: rgba(99,102,241,0.22) !important;
}

/* Avatars */
[data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessageAvatarAssistant"] {
    border-radius: 11px !important;
    box-shadow: var(--shadow-sm) !important;
    border: 1px solid var(--border-subtle) !important;
}
[data-testid="stChatMessageAvatarUser"] {
    background: linear-gradient(145deg, #2A2D37, #1A1C22) !important;
    color: var(--text-primary) !important;
}
[data-testid="stChatMessageAvatarAssistant"] {
    background: linear-gradient(145deg, var(--accent), #4338CA) !important;
    color: #fff !important;
}

/* ============================================================
   BOTTOM DOCK — kill default light bar, float input on canvas
   ============================================================ */
[data-testid="stBottom"],
[data-testid="stBottom"] > div,
[data-testid="stBottomBlockContainer"],
[data-testid="stBottom"] [data-testid="stVerticalBlock"] {
    background: transparent !important;
    box-shadow: none !important;
    border: none !important;
}
[data-testid="stBottomBlockContainer"] {
    max-width: 820px !important;
    margin: 0 auto !important;
    padding-top: 0.75rem !important;
    padding-bottom: 1.75rem !important;
}

/* ============================================================
   CHAT INPUT — flawless rounded field, crisp focus ring
   ============================================================ */
[data-testid="stChatInput"] {
    background: var(--surface-glass) !important;
    backdrop-filter: blur(20px) saturate(140%) !important;
    -webkit-backdrop-filter: blur(20px) saturate(140%) !important;
    border: 1px solid var(--border-strong) !important;
    border-radius: var(--radius-lg) !important;
    box-shadow: var(--shadow-lg) !important;
    transition: border-color 0.15s var(--ease), box-shadow 0.15s var(--ease);
}
[data-testid="stChatInput"]:focus-within {
    border-color: var(--accent) !important;
    box-shadow: var(--shadow-lg), 0 0 0 3px var(--accent-ring) !important;
}
/* neutralize BaseWeb inner wrappers that carry a white background */
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] [data-baseweb="textarea"],
[data-testid="stChatInput"] [data-baseweb="base-input"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}
[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: var(--text-primary) !important;
    -webkit-text-fill-color: var(--text-primary) !important;
    caret-color: var(--accent) !important;
    font-size: 0.95rem !important;
    font-weight: 400 !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: var(--text-tertiary) !important;
    -webkit-text-fill-color: var(--text-tertiary) !important;
}

/* submit button inside chat input */
[data-testid="stChatInputSubmitButton"] {
    background: var(--accent) !important;
    border-radius: 11px !important;
    color: #fff !important;
    transition: background 0.15s var(--ease), transform 0.15s var(--ease) !important;
}
[data-testid="stChatInputSubmitButton"]:hover:not(:disabled) {
    background: var(--accent-hover) !important;
    transform: translateY(-1px);
}
[data-testid="stChatInputSubmitButton"]:disabled { opacity: 0.4 !important; }

/* ============================================================
   TEXT INPUTS (sidebar system prompt)
   ============================================================ */
.stTextInput [data-baseweb="input"],
.stTextInput [data-baseweb="base-input"] {
    background: var(--bg-elev-1) !important;
    border: none !important;
}
.stTextInput > div > div > input,
.stTextInput input {
    background: var(--bg-elev-1) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text-primary) !important;
    -webkit-text-fill-color: var(--text-primary) !important;
    caret-color: var(--accent) !important;
    font-size: 0.9rem !important;
    padding: 0.6rem 0.8rem !important;
    transition: border-color 0.15s var(--ease), box-shadow 0.15s var(--ease) !important;
}
.stTextInput > div > div > input:focus,
.stTextInput input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px var(--accent-ring) !important;
}
.stTextInput input::placeholder { color: var(--text-tertiary) !important; }
.stTextInput label { color: var(--text-secondary) !important; font-size: 0.8rem !important; font-weight: 500 !important; }

/* ============================================================
   BUTTONS
   ============================================================ */
.stButton > button {
    background: var(--bg-elev-1) !important;
    color: var(--text-primary) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius-sm) !important;
    width: 100% !important;
    font-weight: 500 !important;
    font-size: 0.88rem !important;
    letter-spacing: -0.01em !important;
    padding: 0.55rem 0.9rem !important;
    box-shadow: var(--shadow-sm) !important;
    transition: all 0.15s var(--ease) !important;
}
.stButton > button:hover {
    background: var(--accent-soft) !important;
    border-color: var(--accent) !important;
    color: #fff !important;
    transform: translateY(-1px);
    box-shadow: var(--shadow-md) !important;
}
.stButton > button:active { transform: translateY(0); }

/* ============================================================
   SCROLLBAR + CHROME
   ============================================================ */
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb {
    background: rgba(255,255,255,0.08);
    border-radius: 8px;
    border: 2px solid transparent;
    background-clip: padding-box;
}
::-webkit-scrollbar-thumb:hover { background: rgba(255,255,255,0.16); background-clip: padding-box; }

/* ============================================================
   EMPTY STATE — centered welcome (pre-chat)
   ============================================================ */
.ent-empty {
    display: flex; flex-direction: column; align-items: center;
    text-align: center; gap: 0.6rem;
    padding: 3.5rem 1rem 2rem;
    animation: msgIn 0.4s var(--ease);
}
.ent-empty-glyph {
    width: 52px; height: 52px; border-radius: 15px;
    display: grid; place-items: center;
    font-size: 1.35rem; color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid rgba(99,102,241,0.22);
    box-shadow: var(--shadow-md);
    margin-bottom: 0.4rem;
}
.ent-empty-title {
    font-size: 1.35rem; font-weight: 600; letter-spacing: -0.03em;
    color: var(--text-primary);
}
.ent-empty-sub {
    font-size: 0.9rem; font-weight: 400; letter-spacing: -0.005em;
    color: var(--text-tertiary); max-width: 30rem; line-height: 1.55;
}

#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }
</style>
"""
