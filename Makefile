virtual:
	python -m venv venv_rag

virtual_up:
	source venv_rag/bin/activate

virtual_down:
	deactivate

freeze:
	pip freeze > requirements.txt

install:
	pip install -r requirements.txt
load:
	python -m venv venv_rag
	source venv_rag/bin/activate
	pip install -r requirements.txt

