p=r"runner\serve.py"
lines=open(p,encoding="utf-8").read().split("\n")
print("\n".join(lines[95:150]))
print("---- _static head")
i=[n for n,ln in enumerate(lines) if "def _static" in ln][0]
print("\n".join(lines[i:i+25]))
