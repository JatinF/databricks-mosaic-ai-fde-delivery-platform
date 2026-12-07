.PHONY: test experiments

test:
	py -3.12 -m pytest

experiments:
	py -3.12 -m mosaic_fde.experiments
