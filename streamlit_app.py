"""EchoGuide Dubai on Streamlit Community Cloud."""
from pathlib import Path
import hashlib
import tarfile
import tempfile

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="EchoGuide | Dubai travel guide",
    page_icon="🚇",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# The component owns its own scroll areas, navigation and responsive layout.
st.html("""
<style>
    [data-testid="stHeader"] {display: none;}
    [data-testid="stMainBlockContainer"], .block-container {
        max-width: none;
        margin: 0;
        padding: 0;
    }
    [data-testid="stVerticalBlock"] {gap: 0;}
    iframe[title*="echoguide"] {
        display: block;
        width: 100%;
        height: 100vh;
        height: 100dvh;
        border: 0;
    }
</style>
""")


@st.cache_resource(show_spinner=False)
def prepare_browser_files(checksum: str) -> str:
    """Unpack the bundled static web component once for this Streamlit instance."""
    package = Path(__file__).with_name("echoguide-web.tar.gz")
    if hashlib.sha256(package.read_bytes()).hexdigest() != checksum:
        raise RuntimeError("EchoGuide web assets do not match this release.")
    target = Path(tempfile.mkdtemp(prefix="echoguide-"))
    with tarfile.open(package, mode="r:gz") as bundle:
        for entry in bundle:
            if not entry.isfile():
                raise ValueError("Only static files are allowed in this bundle.")
            file = (target / entry.name).resolve()
            if not file.is_relative_to(target.resolve()):
                raise ValueError("Invalid component asset name.")
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(bundle.extractfile(entry).read())
    return str(target)


# Streamlit serves the full interface and Python engine from this repository.
# No user conversations or coordinates pass through the shared Streamlit server.
guide = components.declare_component(
    "echoguide", path=prepare_browser_files("f6ad2e6157b836c5d2623cba0ad7be437f49d4d21cbda7cce9fd5d3f99c02472")
)
guide(key="echoguide-dubai", default=None)
