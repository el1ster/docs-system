---
id: arch-overview
title: Architecture
type: architecture
summary: The single-module CLI, its one external dependency (open-meteo geocoding API) and the current data flow, which stops at coordinates.
status: draft
quality: unrated
tags: [architecture]
links: [vision]
updated: 2026-11-27
covers: [weathercli/, pyproject.toml]
---

# Architecture

> TL;DR: One Python module reads a city name from the command line, resolves it through the open-meteo geocoding API and prints the coordinates. Purpose and audience: [[vision]].

## Parts and their roles

| Part | Where | Role |
|---|---|---|
| CLI entry point | `weathercli/main.py`, function `main()`; console script `weathercli` in `pyproject.toml` | Reads the city, calls the API, prints the result |
| open-meteo geocoding API | `https://geocoding-api.open-meteo.com/v1/search` | External service that turns a city name into coordinates |
| `requests` | `dependencies` in `pyproject.toml` | HTTP client, the only declared dependency |

## Connections and data flows

1. The user passes the city as the first command-line argument.
2. `main()` sends a GET request to the geocoding API with the parameter `name=<city>`.
3. `main()` takes the first entry of `results` in the response.
4. It prints the city, latitude and longitude.

TODO: the README says the tool prints the weather, but the code stops at geocoding. Confirm whether the forecast request is planned or missing from this snapshot.

## Boundaries and constraints

- There is no input validation or error handling: a missing argument or an unknown city raises an exception.
- `main()` is not called at module level and the package has no `__main__.py`, so the `python -m weathercli Berlin` command from the README does not run it. The installed `weathercli` console script is the only path that calls `main()`. TODO: fix the README or add `__main__.py`.
- Every run needs network access to the open-meteo API.

## Related decisions

No decisions are recorded yet.
