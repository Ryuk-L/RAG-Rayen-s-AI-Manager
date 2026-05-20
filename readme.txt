python -m venv venv
venv\Scripts\activate  

pip install -r .\requirements.txt

uvicorn main:app 
streamlit run app.py
