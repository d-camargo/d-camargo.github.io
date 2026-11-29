# Gate de verificacao do site.
#
# Existe principalmente para o motor do Hermes: o `detect_test_cmd` do
# planexec.py procura `test/test_*.py` ou um alvo `test:` num Makefile. Sem um
# dos dois, `run_tests` devolve None, e no `do_review` a expressao
# `approved = said_ok and (ok2 is not False)` aprova na palavra do Opus, sem
# fato nenhum por tras. Como aqui o push publica direto em producao
# (gh-pages -> dcamargo.com.br), um template Liquid quebrado iria ao ar.
#
# `jekyll build` sai != 0 em erro de Liquid, frontmatter invalido ou include
# ausente, entao ele e o gate honesto deste projeto.

.PHONY: test build content serve unit

# Tres verificacoes independentes: o build pega template quebrado, o
# check-content pega texto fora das regras da casa e frontmatter incompleto,
# e o unit roda testes unitarios (ex: indexnow).
# `content` e `unit` rodam primeiro por serem instantaneos — falham rapido antes do container.
test: content unit build

unit:
	python3 -m unittest discover -s bin -p 'test_*.py'

content:
	bin/check-content.py

build:
	./serve.sh --build

serve:
	./serve.sh
