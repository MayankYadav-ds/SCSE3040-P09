# SCSE3040 Practical 09 — Describing the Service to a Cluster

**Student:** Mayank Yadav  
**Roll number:** 24CSEU1494  
**Batch:** 56  
**Laboratory session:** 02 December 2026

This submission defines a Kubernetes Deployment and Service for `delivery-api:1.0`, checks that the Service selector matches the Pod labels, and configures readiness and liveness probes.

## Files

- `manifests/deployment.yaml` — three replicas with HTTP readiness and liveness probes.
- `manifests/service.yaml` — ClusterIP Service `delivery-api-v2-svc`, selecting `app: delivery-api`.
- `validate_manifests.py` — parses both YAML documents and checks selectors and probe delays.
- `SCSE3040_P09_24CSEU1494.pdf` — submission copy.
- `evidence/` — selector, probe, and self-check captures.

## Validate

Requires Python and PyYAML (available in the course environment):

```bash
python validate_manifests.py
```

The app listens on container port 8000 and the manifest health checks use `GET /health`.

## Probe behavior

A failed readiness probe removes the Pod from Service traffic until it becomes ready. Repeated liveness probe failures cause Kubernetes to restart the container.
