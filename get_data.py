from pathlib import Path
from urllib.request import urlretrieve

BASE_URL = "https://media.githubusercontent.com/media/StackExchange/Survey/main/packages/archive/2026/"
FILES = ["survey_results_public.csv", "survey_results_schema.csv"]
DATA_DIR = Path(__file__).parent / "data"

DATA_DIR.mkdir(exist_ok=True)
for name in FILES:
    target = DATA_DIR / name
    if target.exists():
        print(f"Déjà présent : {target}")
    else:
        print(f"Téléchargement de {BASE_URL + name} ...")
        urlretrieve(BASE_URL + name, target)
        print(f"Enregistré : {target} ({target.stat().st_size / 1e6:.1f} Mo)")
