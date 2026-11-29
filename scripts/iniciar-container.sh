#!/bin/sh
set -eu
# Volumes novos da Railway são montados como root. O Java roda como moeda.
if [ "$(id -u)" = 0 ]; then
    chown moeda:moeda /app/dados
    exec gosu moeda java -XX:MaxRAMPercentage=70 -jar /app/app.jar "$@"
fi
exec java -XX:MaxRAMPercentage=70 -jar /app/app.jar "$@"
