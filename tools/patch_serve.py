p=r"runner\serve.py"
s=open(p,encoding="utf-8").read()
n=s.count('with target.open("rb") as handle:')
print("opens:",n)
s=s.replace('with target.open("rb") as handle:','with self._open(target) as handle:')
open(p,"w",encoding="utf-8").write(s)
print("replaced ->", s.count('with self._open(target) as handle:'))
