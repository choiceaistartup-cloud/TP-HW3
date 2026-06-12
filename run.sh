#!/bin/bash

case "$1" in
  build_generator)
    docker build -t generator ./generator
    ;;

  run_generator)
    mkdir -p data
    docker run --rm -v "$(pwd)/data:/data" generator
    ;;

  create_local_data)
    mkdir -p local_data
    python3 generator/generate.py local_data
    ;;

  build_reporter)
    docker build -t reporter ./reporter
    ;;

  run_reporter)
    mkdir -p data
    docker run --rm -v "$(pwd)/data:/data" reporter
    ;;

  structure)
    find . -not -path '*/node_modules/*' -not -path '*/.git/*' | sort
    ;;

  clear_data)
    rm -f data/*.csv data/*.html
    ;;

  inside_generator)
    docker run --rm -it -v "$(pwd)/data:/data" --entrypoint ls generator /data
    ;;

  inside_reporter)
    docker run --rm -it -v "$(pwd)/data:/data" --entrypoint ls reporter /data
    ;;

  report_server)
    docker run --rm -d --name report-server -p 8080:80 -v "$(pwd)/data:/usr/share/nginx/html:ro" nginx:alpine
    echo "Сервер запущен на http://localhost:8080/report.html"
    ;;

  *)
    echo "Использование: ./run.sh {build_generator|run_generator|create_local_data|build_reporter|run_reporter|structure|clear_data|inside_generator|inside_reporter|report_server}"
    exit 1
    ;;
esac
