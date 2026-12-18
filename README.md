# Python Data Dashboard

This application will allow the users to explore and also analyse the repository data such as the programming languages, stars, forks and also open issues.
 It is designed for the students and developers that want to explore the organisation repositories of python.

 **Data:** https://api.github.com/orgs/python/repos

 ## Run it

 ```
 python -m pip install -r requirements.txt
 python fetch_data.py  # it retrieves the data from the API
 python load_data.py   # it inserts the data into the database
 streamlit run main.py # it starts the application
 ```

 To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and insert your key (never upload the file)

 ## What is inside it.
 | File | Job |
 | ---|---|
 | `fetch_data.py` | retrieves the data from the API |
 | `load_data.py` | copies the data into the database|
 | `main.py`, `pages/` | streamlit app |
 | `app_model/` | the code: database, users, data, login state, AI|