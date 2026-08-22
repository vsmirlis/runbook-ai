FROM node:22-alpine AS web-build
WORKDIR /web
COPY web/package*.json ./
RUN npm ci
COPY web .
RUN npm run build

FROM python:3.13-slim AS api
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY api/pyproject.toml ./
RUN pip install --no-cache-dir .
COPY api/app app
USER 65532:65532
EXPOSE 4500
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","4500","--no-access-log"]

FROM nginx:1.29-alpine AS web
COPY --from=web-build /web/dist /usr/share/nginx/html
COPY deploy/nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
