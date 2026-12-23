FROM python:3.12-slim-bookworm
ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright PYTHONDONTWRITEBYTECODE=1 HOME=/tmp
RUN pip install --no-cache-dir playwright==1.56.0 && playwright install --with-deps --only-shell chromium && chmod -R a+rX /ms-playwright && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY bot.py ./
COPY mrbot mrbot
COPY tools tools
ARG BOT_UID
ARG BOT_GID
ARG REVISION
USER ${BOT_UID}:${BOT_GID}
ENTRYPOINT ["python","bot.py"]
ENV MR_BUILD=${REVISION}
ENV MR_TIMER_DESCRIPTION="Каждые 20 минут с задержкой до 4 минут. Время следующей попытки для вашего аккаунта — /status."
