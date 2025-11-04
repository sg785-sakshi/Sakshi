ROOTDIR := $(shell pwd)
APP_DIR := $(ROOTDIR)/backend/app

export PYTHONPATH := $(PYTHONPATH):$(ROOTDIR):$(APP_DIR)

run:
	echo $(PYTHONPATH)
	@uvicorn backend.app.main:app --reload

test:
	@cd $(APP_DIR)/api && pytest test_*.py --capture=no
