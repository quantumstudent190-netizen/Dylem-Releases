# Dylem's MCP server (closed source, paid: needs a licence key for every job; listing its tools needs none).
# It downloads the signed, compiled Linux build from this repository's releases; no source code is included.
FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl && rm -rf /var/lib/apt/lists/* \
 && curl -fsSL https://github.com/quantumstudent190-netizen/Dylem-Releases/releases/latest/download/dylem-linux-x64.tar.gz | tar xz -C /opt
ENV PATH=/opt/dylem/bin:$PATH
# Activate inside the container with:  dylem activate YOUR-KEY  (free 7-day trial: https://dylem.pages.dev)
ENTRYPOINT ["dylem", "mcp"]
