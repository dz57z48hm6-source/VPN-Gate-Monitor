import json
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
targets = json.loads((ROOT / "targets.json").read_text(encoding="utf-8"))
results = []

for item in targets:
    name, url = item["name"], item["url"]
    if not url.startswith(("https://", "http://")):
        results.append({"name": name, "url": url, "status": "INVALID_URL",
                        "http_status": None, "response_ms": None,
                        "checked_at": datetime.now(timezone.utc).isoformat()})
        continue
    request = urllib.request.Request(url, headers={"User-Agent": "ServiceMonitor/1.0"})
    started = time.perf_counter()
    code = None
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            code = response.status
        status = "UP" if 200 <= code < 400 else "HTTP_ERROR"
    except urllib.error.HTTPError as exc:
        code = exc.code
        status = "HTTP_ERROR"
    except Exception:
        status = "UNREACHABLE"
    elapsed = round((time.perf_counter() - started) * 1000)
    results.append({
        "name": name, "url": url, "status": status,
        "http_status": code, "response_ms": elapsed,
        "checked_at": datetime.now(timezone.utc).isoformat()
    })

payload = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "results": results
}
(ROOT / "data").mkdir(exist_ok=True)
(ROOT / "data/status.json").write_text(
    json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8"
)
print(json.dumps(payload, ensure_ascii=False, indent=2))
