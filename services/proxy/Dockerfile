# syntax=docker/dockerfile:1

ARG NIM_VERSION=2.2.2
ARG CURL_IMPERSONATE_VERSION=2.4.0

FROM nimlang/nim:${NIM_VERSION}-regular AS builder

ARG CURL_IMPERSONATE_VERSION

RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    curl \
    git \
    libssl-dev \
    && rm -rf /var/lib/apt/lists/*

# Fetch prebuilt libcurl-impersonate shared library for the target architecture
RUN ARCH="$(uname -m)" \
    && curl -fsSL "https://github.com/lexiforest/curl-impersonate/releases/download/v${CURL_IMPERSONATE_VERSION}/libcurl-impersonate-v${CURL_IMPERSONATE_VERSION}.${ARCH}-linux-gnu.tar.gz" \
       -o /tmp/libcurl-impersonate.tar.gz \
    && mkdir -p /opt/libcurl-impersonate \
    && tar -xzf /tmp/libcurl-impersonate.tar.gz -C /opt/libcurl-impersonate \
    && rm -f /tmp/libcurl-impersonate.tar.gz

WORKDIR /app

COPY nimper_proxy.nimble config.nims ./
RUN nimble install -y --depsOnly

COPY src ./src
RUN mkdir -p dist \
    && nim c -d:release -o:dist/nimper-proxy src/nimper_proxy.nim

FROM debian:bookworm-slim AS runtime

RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    libssl3 \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /opt/libcurl-impersonate/libcurl-impersonate* /usr/local/lib/
RUN ldconfig

COPY --from=builder /app/dist/nimper-proxy /usr/local/bin/nimper-proxy

RUN mkdir -p /var/cache/nimper-proxy/certs

ENV NIMPER_BIND=0.0.0.0 \
    NIMPER_PORT=8080 \
    NIMPER_CA_DIR=/var/cache/nimper-proxy/certs

EXPOSE 8080

ENTRYPOINT ["/usr/local/bin/nimper-proxy"]
