# Architecture

The app is one Flask module (app/main.py) with an in-memory dict of items. SQLAlchemy is a dependency but is not used yet.

## Deployment how-to

To deploy: build the image, push it, run `kubectl apply -f k8s/`. Roll back with `kubectl rollout undo`.

## Why Flask
We chose Flask because the team knows it. See also [old design](old/design-v1.md).
