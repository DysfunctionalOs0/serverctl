# serverctl

A small Python CLI for managing container-based servers with Docker Compose.
This is an early starting point: each server is an existing Compose project, and
serverctl forwards a few common lifecycle commands to Docker Compose.

## Requirements and installation

- Python 3.9 or newer
- Docker with the `docker compose` plugin and access to a Docker daemon
- An existing Docker Compose file for your server

Install from a checkout:

```sh
python3 -m pip install .
```

## Usage

Pass the Compose file before the command:

```sh
serverctl --file /path/to/compose.yaml up
serverctl --file /path/to/compose.yaml status
serverctl --file /path/to/compose.yaml logs --follow
serverctl --file /path/to/compose.yaml down
```

`up` runs `docker compose up -d`, `status` runs `docker compose ps`, and
`logs` runs `docker compose logs`. `down` runs `docker compose down`, which
removes the project's containers and networks; it does not request volume
removal. Docker Compose determines the project name, file interpolation, and
resource behavior. Only use Compose files you trust: starting a project can
create containers and other resources on your Docker host.

Use `serverctl --help` or `serverctl --file compose.yaml logs --help` for CLI
options. Docker Compose output and exit statuses are passed through.

## Development

From the checkout, run the standard-library tests with:

```sh
PYTHONPATH=src python3 -m unittest discover -s tests
```

## License

MIT; see [LICENSE](LICENSE).
