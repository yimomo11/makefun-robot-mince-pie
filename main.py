from pathlib import Path

TEXT = 'I removed the last mince pie to protect your blood sugar; my own guilt is at 94% and charging.'

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
print(TEXT)
