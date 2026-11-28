from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from forge_engine.cards import CardService
db = CardService(ROOT / "forge_engine").database
assert len(db.reference["cards"]) == 120
assert len(db.effective) == 58
assert len(db.all_unique_rvas()) == 369
assert db.effective["HumanBarracks"][1] == 0x4C8778
assert db.effective["OrcBarracks"][1] == 0x4C8808
print("Numeric card catalog: PASS")
