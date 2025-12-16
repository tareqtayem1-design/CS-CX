@echo off 
title Floward Refund Calculator 
echo Starting Floward Calculator... 
py -m pip install -r requirements.txt >nul 2>&1 
py -m streamlit run app_streamlit.py 
pause 
