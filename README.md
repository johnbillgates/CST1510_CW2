# GitHub Python Org Repo Explorer

A small Streamlit app for exploring public repositories from the GitHub python organization. It fetches repo data from the GitHub API, stores it in a local SQLite database, and lets a logged-in user browse, chart, manage, and ask AI questions about the dataset.

**Data:** GitHub REST API — https://api.github.com/orgs/python/repos (public repository metadata).

## Run it

`
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
python -m streamlit run main.py       # start the app
`

To use the Ask AI page, copy .streamlit/secrets.toml.example to .streamlit/secrets.toml and put your key in it . This project is configured for a local OmniRoute endpoint (you are use openai )  set AI_API_KEY in the environment or in secrets.toml.

## What is in it

| File | Job |
|---|---|
| etch_data.py | gets the data from the API |
| load_data.py | copies it into the database |
| main.py, pages/ | the Streamlit app |
| pp_model/ | the code: database, users, data, login state, AI |
| 	ests/ | automatic checks (no internet / no real API key) |

## Notes

- **DATA/app.db, DATA/users.txt, and .streamlit/secrets.toml are local/private and are not committed.**
- Run tests with python -m pytest.