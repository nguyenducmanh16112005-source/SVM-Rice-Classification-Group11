"""Ghi phiên bản thư viện của môi trường thực tế khi chạy."""
from pathlib import Path
import platform, subprocess, sys
root = Path(__file__).resolve().parents[1]
p = root / 'requirements_local.txt'
freeze = subprocess.check_output([sys.executable, '-m', 'pip', 'freeze'], text=True)
p.write_text(f'# Python {platform.python_version()}\n# {platform.platform()}\n' + freeze, encoding='utf-8')
print(p)
