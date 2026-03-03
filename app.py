import logging

import streamlit as st

from src.cv_parser import extract_text_from_bytes
from src.llm_providers import get_provider
from src.proposal_generator import generate

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")

st.set_page_config(
    page_title="Upwork Proposal Generator",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
/* ── Chrome ─────────────────────────────────────────────────── */
#MainMenu, footer { visibility: hidden; }
.block-container { padding-top: 2.5rem !important; max-width: 1200px; }

/* ── Background ─────────────────────────────────────────────── */
.stApp { background: #f0f4f8; }

/* ── Typography ─────────────────────────────────────────────── */
h1 {
    font-weight: 800 !important;
    font-size: 2.4rem !important;
    color: #0d47a1 !important;
    letter-spacing: -0.5px;
}
h3 {
    color: #1565c0 !important;
    font-weight: 700 !important;
}

/* ── Inputs ─────────────────────────────────────────────────── */
[data-testid="stFileUploadDropzone"] {
    background: white !important;
    border: 2px dashed #90afd4 !important;
    border-radius: 12px !important;
    transition: border-color 0.2s;
}
[data-testid="stFileUploadDropzone"]:hover {
    border-color: #1565c0 !important;
}
textarea {
    background: white !important;
    border: 1.5px solid #c5d3e8 !important;
    border-radius: 10px !important;
    font-size: 0.9rem !important;
    line-height: 1.6 !important;
}
textarea:focus {
    border-color: #1565c0 !important;
    box-shadow: 0 0 0 3px rgba(21,101,192,0.12) !important;
}
.stTextInput > div > div > input {
    background: white !important;
    border: 1.5px solid #c5d3e8 !important;
    border-radius: 10px !important;
}
.stTextInput > div > div > input:focus {
    border-color: #1565c0 !important;
    box-shadow: 0 0 0 3px rgba(21,101,192,0.12) !important;
}

/* ── Buttons ─────────────────────────────────────────────────── */
[data-testid="baseButton-primary"] {
    background: linear-gradient(135deg, #1565c0 0%, #0d47a1 100%) !important;
    color: white !important;
    font-size: 1.05rem !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 10px !important;
    height: 3rem !important;
    letter-spacing: 0.02em !important;
    box-shadow: 0 4px 14px rgba(21,101,192,0.35) !important;
    transition: all 0.2s ease !important;
}
[data-testid="baseButton-primary"]:hover {
    box-shadow: 0 6px 20px rgba(21,101,192,0.55) !important;
    transform: translateY(-1px) !important;
}
[data-testid="baseButton-primary"]:disabled {
    background: #b0bec5 !important;
    box-shadow: none !important;
    transform: none !important;
}
/* ── Tabs ────────────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    background: #dce8f5;
    border-radius: 10px;
    padding: 4px;
    gap: 4px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    font-weight: 600;
    font-size: 0.95rem;
    padding: 0.4rem 1.4rem;
    color: #546e7a;
    background: transparent;
    border: none;
}
.stTabs [aria-selected="true"] {
    background: white !important;
    color: #1565c0 !important;
    box-shadow: 0 1px 6px rgba(0,0,0,0.1);
}
.stTabs [data-baseweb="tab-border"] { display: none; }
.stTabs [data-baseweb="tab-panel"] { padding-top: 1.2rem; }

/* ── Alerts ──────────────────────────────────────────────────── */
[data-baseweb="notification"] { border-radius: 10px !important; }
.stAlert { border-radius: 10px; }

/* ── Divider ─────────────────────────────────────────────────── */
hr { border-color: #cdd9e8 !important; margin: 1.2rem 0 !important; }
</style>
""", unsafe_allow_html=True)


# ── Header ────────────────────────────────────────────────────────────────────
st.title("Upwork Proposal Generator")
st.caption("Upload your CV and add a job description to generate a tailored proposal and skill gap analysis.")

st.markdown("<br>", unsafe_allow_html=True)

# ── Inputs ────────────────────────────────────────────────────────────────────
col_left, col_right = st.columns(2, gap="large")

with col_left:
    st.subheader("Your CV")
    uploaded_cv = st.file_uploader("Upload CV (PDF)", type=["pdf"], label_visibility="collapsed")
    if uploaded_cv:
        st.success(f"Loaded: {uploaded_cv.name}")

with col_right:
    st.subheader("Job Description")
    jd_text = st.text_area(
        "Job description",
        height=270,
        placeholder="Paste the full job description from Upwork...",
        label_visibility="collapsed",
    )

st.divider()

# ── Generate button ───────────────────────────────────────────────────────────
can_generate = uploaded_cv is not None and bool(jd_text.strip())
generate_btn = st.button(
    "Generate Proposal",
    type="primary",
    disabled=not can_generate,
    use_container_width=True,
)

if not can_generate and not generate_btn:
    if not uploaded_cv:
        st.info("Upload your CV PDF to get started.")
    elif not jd_text.strip():
        st.info("Paste the job description to continue.")

# ── Output ────────────────────────────────────────────────────────────────────
if generate_btn and can_generate:
    with st.spinner("Analysing CV and generating proposal..."):
        try:
            cv_text = extract_text_from_bytes(uploaded_cv.read())
            if not cv_text.strip():
                st.error("Could not extract text from the PDF. Make sure it's not a scanned image-only PDF.")
                st.stop()
            provider = get_provider()
            result = generate(cv_text, jd_text.strip(), provider)
        except ValueError as e:
            st.error(str(e))
            st.stop()
        except Exception as e:
            st.error(f"Something went wrong: {e}")
            st.stop()

    st.success("Done!")
    tab_proposal, tab_gaps = st.tabs(["Proposal", "Gap Analysis"])

    with tab_proposal:
        proposal = result["proposal"] or ""
        if proposal.strip():
            word_count = len(proposal.split())
            st.caption(f"{word_count} words")
            with st.container(border=True):
                st.markdown(proposal)
        else:
            st.warning("The model returned an empty proposal. Check the terminal logs for details.")
            st.code(repr(proposal), language="text")
        st.divider()
        st.download_button(
            label="Download proposal as .txt",
            data=proposal,
            file_name="proposal.txt",
            mime="text/plain",
        )

    with tab_gaps:
        gaps = result["gaps"] or ""
        if gaps.strip():
            with st.container(border=True):
                st.markdown(gaps)
        else:
            st.warning("The model returned an empty gap analysis. Check the terminal logs for details.")
            st.code(repr(gaps), language="text")
