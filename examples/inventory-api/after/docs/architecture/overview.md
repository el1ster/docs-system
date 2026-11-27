---
id: arch-overview
title: Architecture
type: architecture
summary: "Structure of the inventory-api service: one Flask module with in-memory storage, plus the rationale for Flask."
status: draft
quality: weak
tags: [architecture]
links: [arch-design-v1, adr-0001-flask-over-django, adr-0002-in-memory-storage, guide-deploy]
updated: 2026-11-27
---

# Architecture

> TL;DR: One Flask module with in-memory storage; no database in use yet. Earlier design: [[arch-design-v1]]. Decisions: [[adr-0001-flask-over-django]], [[adr-0002-in-memory-storage]]. Deployment steps: [[guide-deploy]].

The app is one Flask module (app/main.py) with an in-memory dict of items. SQLAlchemy is a dependency but is not used yet.

## Why Flask
We chose Flask because the team knows it. See also [old design](../archive/design-v1.md).
