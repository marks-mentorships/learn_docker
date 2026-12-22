docker run --name dlearn-count -v "$PWD/data:/data:ro" python:3.13.18-slim-bookworm python /data/count.py
