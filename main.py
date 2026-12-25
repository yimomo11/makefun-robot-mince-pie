from pathlib import Path

TEXT = 'I ate the last mince pie because the cat was circling it, and unlike me, she has never once apologised or updated her firmware.'

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
print(TEXT)
