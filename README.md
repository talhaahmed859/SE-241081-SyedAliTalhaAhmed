# DevOps Assignment 1 – CI/CD with GitHub Actions

**Student:** Syed Ali Talha Ahmed  
**Roll Number:** SE-241081

This repository demonstrates a GitHub Actions workflow that starts automatically only when code is pushed to `main`.

## Workflow behavior

- Push to `main`: workflow runs.
- Push a second change to `main`: another run starts automatically.
- Push a change to `test`: no workflow run starts.

## Run tests locally

```bash
python3 -m unittest -v
```

## Workflow file

`.github/workflows/main.yml`

The workflow listens only to pushes on `main`. No Docker is used.
Testing branch trigger behavior
Testing branch trigger behavior
Testing branch trigger behavior
