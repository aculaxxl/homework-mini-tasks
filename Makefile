.PHONY: d-homework-i-run d-homework-i-purge

d-homework-i-run:
	docker-compose run --rm --build app

d-homework-i-purge:
	docker-compose down --volumes --remove-orphans