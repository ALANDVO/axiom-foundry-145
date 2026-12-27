# axiom-foundry-145

Current version: `1.0.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


**Wan: Open and Advanced Large-Scale Video Generative Models**

A developer-focused platform for text-to-video and image-to-video generation using Wan-style models.

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Visit http://localhost:8000/docs for the interactive API docs.

## API

- `GET /healthz` — Health check
- `GET /diagnose` — Package and environment diagnostics
- `GET /` — Root endpoint

## Contact

- Website: https://alanvo.net
- X: https://x.com/alanvoasi

## License

Apache License 2.0

Maintainer: Alan Vo <alanvo@gmail.com>
