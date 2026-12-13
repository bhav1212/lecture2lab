import zipfile

import streamlit as st
from dotenv import load_dotenv

from lecture2lab.build import EXAMPLE, build, choose, extract
from lecture2lab.units import UNITS

load_dotenv()
st.set_page_config(page_title="Lecture to Lab")
st.title("Lecture to Lab")
st.write(
    "Choose the learning objectives before handing students a notebook. Solutions stay in a separate instructor folder."
)
outline = st.text_area(
    "Topic outline",
    placeholder="For example: precision and recall with imbalanced classes",
)
upload = st.file_uploader(
    "Or upload slides you have permission to use", type=["pdf", "pptx"]
)
with st.expander("Optional model-assisted unit selection"):
    model = st.checkbox("Use the configured model to match objectives")
    consent = st.checkbox(
        "Allow sending lecture excerpts to my configured hosted provider"
    )
if st.button("Build lab" if outline or upload else "Run example", type="primary"):
    st.session_state.pop("lab", None)
    try:
        text = (
            extract(upload.name, upload.getvalue()) if upload else (outline or EXAMPLE)
        )
        keys = choose(text, model, consent)
        st.session_state["lab"] = (keys, build(keys))
    except (ValueError, zipfile.BadZipFile) as exc:
        st.error(str(exc))
if "lab" in st.session_state:
    keys, archive = st.session_state["lab"]
    st.subheader("Learning objectives")
    for k in keys:
        st.write(UNITS[k].objective)
    st.caption(
        f"{len(keys)} graded exercises, a student quiz, and separate reference solutions."
    )
    st.download_button(
        "Download lab ZIP", archive, "lecture-lab.zip", "application/zip"
    )
