---
id: guide-setup
title: Setup
type: howto
summary: How to install dependencies and start inventory-api locally. The start command and the port in it disagree with the code.
status: stale
quality: weak
tags: [guides]
links: [ref-api]
updated: 2026-11-27
---

# Setup

> TL;DR: Steps to install and run inventory-api locally. Marked stale: the start command and the port disagree with the code. Endpoints are in [[ref-api]].

Back to the [project README](../README.md).

1. Create a virtualenv and run `pip install -r requirements.txt`.
2. Start the server with `make run`.
3. Open http://localhost:5000/items.

The default port is 5000.
