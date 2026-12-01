# ESClient

`ESCaptcha` is the Python client for EchoSolutions. It provides a small CapSolver-style API for creating solver tasks and polling their results.

## Features

- Simple `SolverClient` for task creation and polling.
- Typed task classes through `ESCaptcha.tasks`.
- Optional proxy and solver-specific settings where supported.
- Clear errors when a task fails instead of an indefinite polling loop.
- Python 3.10+ and only `requests` as an HTTP dependency.

## Installation

Install directly from GitHub:

```bash
python -m pip install git+https://github.com/EchoScrapy/ESClient.git
```

For local development:

```bash
python -m pip install .
```

## Quick start

Set your client key and the EchoSolutions server URL, then create a task and wait for its solution:

```python
import os

from ESCaptcha.client import SolverClient
from ESCaptcha.tasks import ReCaptchaV3TaskProxyLess

client = SolverClient(
    api_key=os.environ["SOLVER_API_KEY"],
    base_url=os.environ.get("SOLVER_BASE_URL", "http://127.0.0.1:8000"),
)

task = ReCaptchaV3TaskProxyLess(
    url="https://2captcha.com/demo/recaptcha-v3",
    site_key="6LfB5_IbAAAAAMCtsjEHEHKqcB9iQocwwxTiihJu",
    action="demo_action",
)

task_id = client.create_task(task.to_dict())
solution = client.get_task_result(task_id)
print(solution["gRecaptchaResponse"])
```

Use the environment variables below instead of hardcoding local credentials:

| Variable | Purpose |
|---|---|
| `SOLVER_API_KEY` | The `clientKey` issued by the server |
| `SOLVER_BASE_URL` | Server origin, for example `http://127.0.0.1:8000` |

## Supported task classes

| Category | Task classes |
|---|---|
| reCAPTCHA | `ReCaptchaV2TaskProxyLess`, `ReCaptchaV3TaskProxyLess`, `ReCaptchaAndroidTaskProxyLess` |
| Geetest | `GeeTestTaskProxyLess`, `GeeTestV4TaskProxyLess` |
| Cloudflare | `CloudflareJsdTaskProxyLess`, `TurnstileTaskProxyLess` |
| DataDome | `DataDomeTaskProxyLess`, `DataDomeSliderTask`, `DataDomeInterstitialTask` |
| Kasada | `KasadaCTTaskProxyLess`, `KasadaCDTask` |
| TikTok | `TikTok3DTask` |
| Castle | `CastleAndroidTask` |
| FriendlyCaptcha | `FriendlyCaptchaV1TaskProxyLess`, `FriendlyCaptchaTaskProxyLess` |
| Tencent, AWS, and Akamai | `TencentSliderTaskProxyLess`, `AmazonWafTaskProxyLess`, `AkamaiTaskProxyLess` |
| hCaptcha | `HCaptchaTaskProxyLess` |
| Images | `ImageToTextTask` |

The server determines which task types are enabled and which targets are currently supported.

## Client API

### `SolverClient(api_key=None, base_url=None)`

Uses explicit arguments first, then `SOLVER_API_KEY` and `SOLVER_BASE_URL`. Raises `SolverClientError` when either required setting is missing.

### `create_task(task.to_dict())`

Creates a task and returns its task ID.

### `get_task_result(task_id, timeout=120, interval=1.0)`

Polls until the task is ready and returns its solution. It raises `SolverClientError` if the task fails or the timeout expires.

## Result notes

- reCAPTCHA v2 returns `solution["gRecaptchaResponse"]`. The server handles checkbox and audio challenges; optional `user_agent`, `proxy`, and `model` settings control the request identity and local Whisper model.
- Turnstile widgets return `token`; challenge pages return `cf_clearance` with `user_agent`.
- FriendlyCaptcha v1 uses `frc-captcha-solution`; v2 uses `frc-captcha-response`. Both client tasks return `solution["token"]`.
- hCaptcha uses `HCaptchaTaskProxyLess` and returns `solution["token"]` when the local clean-Node drag-drop solver accepts the current challenge.
- DataDome tasks return the `datadome` cookie value with its matching user agent.
- Kasada CT returns verified `token`/`st` and cookies; Kasada CD returns a single-use `x-kpsdk-cd` proof. The Twitch integrity flow verifies protected acceptance.
- TikTok 3D returns coordinates, verification payload metadata, and encrypted `edata`.
- Castle Android returns a locally verified SDK 3.1.1 `token`, `clientId`, and ready-to-merge request `headers`; live Castle acceptance is unverified.
- Tokens and cookies may be one-time, short-lived, IP-bound, or session-bound. Follow the target's requirements.

## Contact

[Telegram: @echo_developer](https://t.me/echo_developer)
