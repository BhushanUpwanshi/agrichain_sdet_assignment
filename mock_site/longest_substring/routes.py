from pathlib import Path
from werkzeug import Request, Response
from mock_site.server import template_env
from src.longest_substring.longest_substring import LongestSubstring

MAX_LENGTH = 10_000

env = template_env(Path(__file__).parent / "templates")
longest_substring_instance = LongestSubstring()

def html(body: str, status:int = 200) -> Response:
    return Response(body, status=status, content_type="text/html; charset=utf-8")

def redirect(location: str) -> Response:
    return Response(status=303, headers={"Location": location})

def show_input_page(request: Request, error: str = "", value: str = "") -> Response:
    return html(env.get_template("input.html").render(error=error, value=value))

def handle_submit(request: Request) -> Response:
    text = request.form.get("input_string", "")
    if text == "":
        return show_input_page(request, error="Please enter a string.")
    if len(text) > MAX_LENGTH:
        return show_input_page(
            request, error = f"Input must be {MAX_LENGTH:,} characters or fewer.", value=text
        )
    
    output = longest_substring_instance.length_of_longest_substring(text)
    return html(env.get_template("result.html").render(output=output))

def placeholder_page(title: str):
    page = env.from_string(
        '{% extends "base.html" %}{% block content %}<h2 data-testid="page-heading">'
        + title
        + "</h2>{% endblock %}"
    )
    return lambda request: html(page.render())

def register(server) -> None:
    server.expect_request("/", method="GET").respond_with_handler(lambda r: redirect("/qa/input"))
    server.expect_request("/qa/input", method="GET").respond_with_handler(show_input_page)
    server.expect_request("/qa/result", method="POST").respond_with_handler(handle_submit)
    server.expect_request("/qa/result", method="GET").respond_with_handler(lambda r: redirect("/qa/input"))
    server.expect_request("/login", method="GET").respond_with_handler(placeholder_page("Login"))
    server.expect_request("/register", method="GET").respond_with_handler(placeholder_page("Register"))
    server.expect_request("/favicon.ico").respond_with_data("", status=204)