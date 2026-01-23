# Install tools
## Install uv
````
curl -LsSf https://astral.sh/uv/install.sh | sh

uv --version

````

## Reload server

````
uv run uvicorn app.main:app --reload
````

