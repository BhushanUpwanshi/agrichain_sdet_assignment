import importlib
import time
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape
from pytest_httpserver import HTTPServer

MOCK_SITE_DIR = Path(__file__).parent
SHARED_TEMPLATES_DIR = MOCK_SITE_DIR / "templates"

def template_env(module_templates_dir: Path) -> Environment:
    return Environment(
        loader = FileSystemLoader([module_templates_dir, SHARED_TEMPLATES_DIR]),
        autoescape = select_autoescape(["html"]),
    )

def find_modules() -> list[str]:
    return sorted(p.parent.name for p in MOCK_SITE_DIR.glob("*/routes.py"))

def register_all(server: HTTPServer) -> None:
    for module_name in find_modules():
        routes = importlib.import_module(f"mock_site.{module_name}.routes")
        routes.register(server)

def start_server(host: str = "127.0.0.1", port: int = 0) -> HTTPServer:
    server = HTTPServer(host=host, port=port)
    register_all(server)
    server.start()
    return server

if __name__ == "__main__":
    server = start_server(port=8000)
    print(f"Mock site running at {server.url_for('/qa/input')}")
    try:
        while server.is_running():
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        server.stop()