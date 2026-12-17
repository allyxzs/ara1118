.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1118 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1118 demo
grafico:
	./bin/ara1118 grafico assets/grafico.svg
serve:
	./bin/ara1118 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1118 grafico /tmp/ara1118-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1118-grafico-check.svg
	./bin/ara1118 demo > /dev/null
	./bin/ara1118 support exemplo/checkin.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
