from __future__ import annotations

import importlib
from contextlib import contextmanager
from typing import Iterator

from playwright.sync_api import sync_playwright

from .config import StealthConfig


@contextmanager
def open_stealth_page(
    config: StealthConfig | None = None,
) -> Iterator[object]:
    active_config = config or StealthConfig.from_env()

    with sync_playwright() as pw:
        launch_kwargs: dict[str, object] = {"headless": active_config.headless}
        executable_path = _resolve_camoufox_executable(active_config)
        if executable_path:
            launch_kwargs["executable_path"] = executable_path

        proxy = _build_proxy(active_config)
        if proxy:
            launch_kwargs["proxy"] = proxy

        browser = pw.firefox.launch(**launch_kwargs)
        context = browser.new_context()
        context.set_default_navigation_timeout(active_config.navigation_timeout_ms)
        context.set_default_timeout(active_config.navigation_timeout_ms)
        page = context.new_page()
        try:
            yield page
        finally:
            context.close()
            browser.close()


def _resolve_camoufox_executable(config: StealthConfig) -> str | None:
    if config.executable_path:
        return config.executable_path

    try:
        camoufox_module = importlib.import_module("camoufox")
    except Exception:
        return None

    for attr_name in ("executable_path", "CAMOUFOX_PATH", "BROWSER_PATH"):
        value = getattr(camoufox_module, attr_name, None)
        if isinstance(value, str) and value:
            return value

    for func_name in ("get_executable_path", "executable", "get_path"):
        candidate = getattr(camoufox_module, func_name, None)
        if callable(candidate):
            try:
                result = candidate()
            except Exception:
                continue
            if isinstance(result, str) and result:
                return result
    return None


def _build_proxy(config: StealthConfig) -> dict[str, str] | None:
    if not config.proxy_enabled:
        return None

    server = config.proxy_server.strip()
    if not server:
        raise ValueError("STEALTH_PROXY_ENABLED=true but STEALTH_PROXY_SERVER is empty.")

    username = config.proxy_username.strip()
    password = config.proxy_password.strip()
    if not username:
        raise ValueError("STEALTH_PROXY_ENABLED=true but STEALTH_PROXY_USERNAME is empty.")
    if not password:
        raise ValueError("STEALTH_PROXY_ENABLED=true but STEALTH_PROXY_PASSWORD is empty.")

    return {"server": server, "username": username, "password": password}
