import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent
sys.path.append(str(project_root))

exec(open("src/dashboard/Home.py", encoding="utf-8").read())