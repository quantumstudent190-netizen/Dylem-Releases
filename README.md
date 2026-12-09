# Dylem

Installers for Dylem, the latest version only. Download from the Releases page or https://dylem.pages.dev

## MCP server (Docker)

`docker build -t dylem .` then point your assistant at `docker run -i --rm dylem`. It starts and lists its tools
without a key; every proof or rewrite needs a Dylem licence (`dylem activate YOUR-KEY`, free 7-day trial at
https://dylem.pages.dev). Dylem is closed source: the image holds only the signed compiled build.
