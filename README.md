# 🏏 IPL Schedule Teller

A Streamlit website that shows:
- Yesterday's IPL match
- Today's IPL match
- Tomorrow's IPL match

It refreshes cached schedule data every **1 day (86400 seconds)**.

## Run locally

1. Install dependencies

```bash
pip install -r requirements.txt
```

2. Start app

```bash
streamlit run streamlit_app.py
```

## Update schedule data

Edit the `IPL_MATCHES` list in `streamlit_app.py` to keep fixtures/results current.
