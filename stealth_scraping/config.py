from __future__ import annotations

import os
from dataclasses import dataclass


def _read_bool(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "y", "on"}


@dataclass(slots=True)
class StealthConfig:
    headless: bool = True
    navigation_timeout_ms: int = 45000
    executable_path: str | None = None
    proxy_enabled: bool = True
    proxy_server: str = "http://t.pr.thordata.net:9999"
    proxy_username: str = ""
    proxy_password: str = ""

    @classmethod
    def from_env(cls) -> "StealthConfig":
        timeout_raw = os.getenv("STEALTH_NAVIGATION_TIMEOUT_MS", "45000")
        try:
            timeout = int(timeout_raw)
        except ValueError:
            timeout = 45000

        executable_path = os.getenv("STEALTH_CAMOUFOX_EXECUTABLE_PATH")
        if executable_path:
            executable_path = executable_path.strip()
        else:
            executable_path = None

        return cls(
            headless=_read_bool("STEALTH_HEADLESS", True),
            navigation_timeout_ms=timeout,
            executable_path=executable_path,
            proxy_enabled=_read_bool("STEALTH_PROXY_ENABLED", True),
            proxy_server=os.getenv("STEALTH_PROXY_SERVER", "http://t.pr.thordata.net:9999"),
            proxy_username=os.getenv("STEALTH_PROXY_USERNAME", ""),
            proxy_password=os.getenv("STEALTH_PROXY_PASSWORD", ""),
        )
