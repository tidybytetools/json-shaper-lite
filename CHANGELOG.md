# Changelog

What changed in json-shaper-lite, newest first.

## 1.2.0 - 2026-12-15

- **Much smaller install.** The `mcp` package is now an optional extra: `pip install "json-shaper-lite[mcp]"`. The basic install no longer pulls in about 30 MB of MCP code. The MCP server works the same when the extra is installed. Without it, `json-shaper-lite-mcp` prints what to install and stops.
- MCP app setups now start the server with `uvx --from "json-shaper-lite[mcp]" json-shaper-lite-mcp`. The old short command `uvx json-shaper-lite mcp` prints the install hint instead of starting.

## 1.1.4 - 2026-12-02

- Links now point to tidybytetools.com. The package is also listed in the MCP Registry as `com.tidybytetools/json-shaper-lite`, under our own domain. No code changes.

## 1.1.3 - 2026-12-02

- MCP Registry listing: plainer description, an icon, and links to the hosted paid version ([API.market](https://api.market/store/tidy-byte-tools/tidy-byte-tools-api)). No code changes.

## 1.1.2 - 2026-11-10

- CSV and Markdown tables no longer drop extra fields or hide missing columns. A row that is longer than the header is now an error (exit 1). A short row keeps every header key and fills the empty ones with null.
- Thank you [Qrytics](https://github.com/Qrytics) for the fix and tests ([#1](https://github.com/tidybytetools/json-shaper-lite/pull/1)).

## 1.1.1 - 2026-11-09

- Point Homepage, Documentation, and the MCP Registry websiteUrl at the official product page on [tidybytetools.github.io](https://tidybytetools.github.io/tools/json-shaper/).
- README: add a clear Links section (Website, Apify cloud version where it exists, Pro on Gumroad) and a short FAQ.

## 1.1.0 - 2026-11-04

- New: a free MCP server, so AI apps like Claude Desktop and Cursor can use it. Start it with `uvx json-shaper-lite mcp` or `json-shaper-lite-mcp`.
- Two tools: `shape_text_to_json` for text in the chat and `shape_file_to_json` for a text file on your computer. Both only read. They never write files or use the internet.
- Listed in the official MCP Registry as `io.github.tidybytetools/json-shaper-lite`.
- Installing with pip now also installs the `mcp` package. The converter file itself still uses only Python's standard library.
- Added a Dockerfile, SECURITY.md, CONTRIBUTING.md and issue templates.

## 1.0.0 - 2026-11-04

- First release.
- Turns `key: value` notes, CSV/TSV and Markdown tables into JSON. Numbers, yes/no and empty values get the right type.
- `--json` gives one clean object for scripts and AI agents. `--quiet` hides the tip line.
- You can install it from PyPI with `pip install json-shaper-lite`.
- Needs Python 3.10 or newer.
