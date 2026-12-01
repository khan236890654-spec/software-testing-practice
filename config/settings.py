"""配置加载器。

根据环境变量 TEST_ENV 读取 config/ 下对应的 yaml 文件。

用法：
    pytest                        # 默认用 dev.yaml
    $env:TEST_ENV="test"; pytest  # 用 test.yaml
"""

import os
from pathlib import Path

import yaml

CONFIG_DIR = Path(__file__).parent
DEFAULT_ENV = "dev"

ENV = os.getenv("TEST_ENV", DEFAULT_ENV)
CONFIG_FILE = CONFIG_DIR / f"{ENV}.yaml"

if not CONFIG_FILE.exists():
    raise FileNotFoundError(f"找不到配置文件 {CONFIG_FILE}，可用的有：{list(CONFIG_DIR.glob('*.yaml'))}")

with open(CONFIG_FILE, encoding="utf-8") as f:
    _cfg = yaml.safe_load(f)

BASE_URL = _cfg["base_url"]
TIMEOUT = _cfg["timeout"]
RETRIES = _cfg.get("retries", 0)
