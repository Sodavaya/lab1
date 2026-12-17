"""Автогенератор проекта Варианта Б (N=34) и вывод карточки скважины."""

from __future__ import annotations

from pathlib import Path
import subprocess

VARIANT_N = 34
ROOT_DIR = Path("well-monitor-advanced")

WELL_CONFIG = {
    "PROJECT_NAME": "Well Monitor",
    "WELL_ID": f"W-{VARIANT_N}",
    "FIELD_NAME": f"Учебное месторождение № {VARIANT_N}",
    "DEPTH_M": 2850 + VARIANT_N,
    "DAILY_RATE_T": round(12.5 + VARIANT_N * 0.01, 2),
}

GITIGNORE_CONTENT = """.venv/
__pycache__/
*.py[cod]
.vscode/
"""

PYPROJECT_CONTENT = f"""[project]
name = "well-monitor-advanced"
version = "0.1.0"
description = "Учебный проект мониторинга нефтяной скважины (вариант Б, N={VARIANT_N})"
requires-python = ">=3.11"
"""

README_CONTENT = f"""# Well Monitor (расширенный трек, N={VARIANT_N})

## Назначение
Учебный проект мониторинга нефтяной скважины с настроенным рабочим местом разработчика.

## Требования
- Python 3.11+
- Visual Studio Code с расширениями Python и Python Debugger
- Git

## Создание окружения
```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1: