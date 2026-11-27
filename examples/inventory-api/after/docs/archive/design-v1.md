---
id: arch-design-v1
title: Design v1 (2025)
type: architecture
summary: Historical 2025 design (Django, PostgreSQL, Celery, OAuth2), replaced by the Flask implementation; kept as history.
status: archived
quality: weak
tags: [architecture]
superseded_by: adr-0001-flask-over-django
links: [arch-overview, adr-0001-flask-over-django]
updated: 2026-11-27
---

# Design v1 (2025)

> TL;DR: Archived 2025 design based on Django, PostgreSQL, Celery and OAuth2. The current structure is in [[arch-overview]]; the choice of Flask over Django is [[adr-0001-flask-over-django]].

The service was planned as a Django app with PostgreSQL and Celery workers for stock sync. Authentication via OAuth2.
