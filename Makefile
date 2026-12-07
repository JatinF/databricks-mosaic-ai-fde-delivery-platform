.PHONY: test experiments

test:
	python -m pytest

experiments:
	python -m mosaic_fde.experiments
