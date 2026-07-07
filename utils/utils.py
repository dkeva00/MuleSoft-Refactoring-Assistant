from pathlib import Path
def ensure(p): Path(p).mkdir(exist_ok=True)
