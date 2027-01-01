FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    bash \
    fortune-mod \
    fortunes-min \
    cowsay \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

ENV PATH="/usr/games:${PATH}"

RUN useradd --create-home --shell /bin/bash appuser

WORKDIR /app

COPY --chown=appuser:appuser wisecow.sh .

RUN sed -i 's/\r$//' wisecow.sh && chmod +x wisecow.sh \
    && chown appuser:appuser /app

USER appuser

EXPOSE 4499

CMD ["./wisecow.sh"]