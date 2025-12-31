artifacts = __pycache__

requirements:
	@pip install -r requirements.txt
clean:
	@rm -rf ${artifacts}

