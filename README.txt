Instructions to Run the Crime Pattern Analyzer Dashboard

1. Create and activate a virtual environment (optional but recommended):

   Windows:
       python -m venv venv
       venv\Scripts\activate

   macOS/Linux:
       python3 -m venv venv
       source venv/bin/activate

2. Install dependencies:
       pip install -r requirements.txt

3. Run the Streamlit app:
       streamlit run app.py

4. Login using one of the user IDs from valid_users.csv:
       Example: user123, officer_01, admin007

5. After login, upload a crime dataset with Latitude and Longitude columns.

6. The app will display clustered zones as potential risky areas.