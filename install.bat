pip install -r requirements.txt
python -m jupyter nbconvert --to script disease_jupyter.ipynb
pyinstaller --onefile disease_jupyter.py