---
id: decisions-log
title: Decisions
type: adr
summary: "Archived log of three early decisions that now live in separate ADR files: Flask instead of Django, in-memory storage, port 5001 for local development."
status: archived
quality: weak
tags: [decisions]
links: [adr-0001-flask-over-django, adr-0002-in-memory-storage, adr-0003-dev-port-5001, arch-overview]
updated: 2026-11-27
---

# Decisions

> TL;DR: Archived: the three decisions were split into [[adr-0001-flask-over-django]], [[adr-0002-in-memory-storage]] and [[adr-0003-dev-port-5001]]. Context: [[arch-overview]].

1. Use Flask instead of Django (2026-01-12): smaller, faster to start.
2. Keep storage in memory until the schema settles (2026-02-03).
3. Port 5001 for local development (2026-03-20).
