# stealth-scraping

Reusable stealth scraping utilities (Camoufox + Playwright + proxy wiring).

## Install (git package)

```powershell
python -m pip install "git+https://github.com/<your-org>/stealth-scraping.git"
python -m playwright install firefox
```

## Install (editable for development)

```powershell
python -m pip install -e .
python -m playwright install firefox
```

## Environment variables

- `STEALTH_HEADLESS` (default: `true`)
- `STEALTH_CAMOUFOX_EXECUTABLE_PATH` (optional)
- `STEALTH_PROXY_ENABLED` (default: `true`)
- `STEALTH_PROXY_SERVER` (default: `http://t.pr.thordata.net:9999`)
- `STEALTH_PROXY_USERNAME`
- `STEALTH_PROXY_PASSWORD`

## Usage

```python
from stealth_scraping import open_stealth_page

with open_stealth_page() as page:
    page.goto("https://ipinfo.thordata.com", wait_until="domcontentloaded")
    print(page.content())
```
