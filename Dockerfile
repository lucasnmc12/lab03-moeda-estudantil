FROM maven:3.9.11-eclipse-temurin-21 AS build
WORKDIR /build
COPY pom.xml .
COPY src ./src
RUN mvn -B verify

FROM eclipse-temurin:21-jre-jammy
RUN apt-get update && apt-get install -y --no-install-recommends gosu \
    && rm -rf /var/lib/apt/lists/* \
    && groupadd --gid 10001 moeda && useradd --uid 10001 --gid moeda --create-home moeda \
    && mkdir -p /app/dados && chown -R moeda:moeda /app
WORKDIR /app
COPY --from=build --chown=moeda:moeda /build/target/moeda-estudantil-0.0.1-SNAPSHOT.jar app.jar
COPY scripts/iniciar-container.sh /app/iniciar-container.sh
RUN chmod +x /app/iniciar-container.sh
ENV SPRING_PROFILES_ACTIVE=prod
EXPOSE 8080
ENTRYPOINT ["/app/iniciar-container.sh"]
