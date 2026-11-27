---
id: guide-deploy
title: "How to: deploy"
type: howto
summary: "Deployment steps for inventory-api moved out of the architecture document: build image, push, apply k8s manifests. Unverified."
status: draft
quality: unrated
tags: [guides]
links: [arch-overview]
updated: 2026-11-27
---

# How to: deploy

> TL;DR: Deployment and rollback steps for inventory-api, moved as is from [[arch-overview]]. Unverified: the `k8s/` directory and the image build do not exist in the repository.

## Deployment how-to

To deploy: build the image, push it, run `kubectl apply -f k8s/`. Roll back with `kubectl rollout undo`.

TODO: verify these steps with the owner (no `k8s/` directory, Dockerfile or registry configuration in the repository); then restructure into the howto template (when to use, numbered steps, how to verify, if it did not work).
