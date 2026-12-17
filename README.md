# EchoGuide Dubai

EchoGuide is a voice and text travel guide for Dubai. Try “How can I check my nol card balance?” followed by “How do I recharge it?” The knowledge base also supports direct lookup by record ID, such as EG0027.

## Run with Streamlit

Use Python 3.12 or newer. Install the dependencies with `python -m pip install -r requirements.txt`, then start the app with `python -m streamlit run streamlit_app.py`. On Community Cloud, select `streamlit_app.py` on the main branch.

## How it works

Streamlit serves the compiled web interface and a Python worker. The release bundle contains the interface, Pyodide runtime, 900 searchable reference records, a 303-entry visitor guide, trained TF-IDF and linear classifier data and local transport maps. The app verifies the bundle before unpacking it. No API key is required.

Chat history stays in the current browser profile. Speech input uses the browser’s recognition service, which may send audio to its provider after consent. Typing also works. Location access is optional.

## Data and limits

Each answer includes its source when available. The transit snapshot covers August to December 2025. Check [RTA](https://www.rta.ae/) for current service. Walking directions use map data from [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) under the Open Database License. The map cannot confirm real-time hazards or conditions. The browser bundle contains runtime and font licence notices.
