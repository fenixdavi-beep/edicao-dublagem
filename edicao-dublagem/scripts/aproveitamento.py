"""Mostra quanto de cada original entrou na montagem e o que era dito logo antes e depois de cada corte.
python -X utf8 aproveitamento.py CORTES.txt PASTA_DOS_ORIGINAIS [--cortes FONTE] [--janela 10]
CORTES.txt: linhas "FONTE E1 | arquivo" e "E1 1:42-1:50". A legenda é o .vtt automático com o mesmo nome do arquivo, em qualquer subpasta.
Sem --cortes sai só o resumo. Com --cortes E5, sai cada corte daquela fonte e a fala vizinha que ficou de fora."""
import argparse, re, subprocess as sp
from collections import defaultdict
from pathlib import Path
a = argparse.ArgumentParser(); a.add_argument("cortes"); a.add_argument("originais"); a.add_argument("--cortes", dest="fonte"); a.add_argument("--janela", type=float, default=10); a = a.parse_args()
seg = lambda x: sum(float(p)*60**i for i, p in enumerate(reversed(x.split(":"))))
mm = lambda t: f"{int(t//60)}:{int(t%60):02d}"

def palavras(p):
    W = []
    for bl in re.split(r"\n\s*\n", p.read_text("utf-8")):
        m = re.search(r"(\S+) --> (\S+)", bl)
        if not m or seg(m[2])-seg(m[1]) < .05: continue
        for ln in bl.split("\n"):
            if "<c>" not in ln: continue
            q = re.split(r"<(\d+:\d+:[\d.]+)>", ln); W.append((seg(m[1]), q[0]))
            W += [(seg(q[i]), q[i+1]) for i in range(1, len(q), 2)]
    W = [(t, re.sub("<.*?>", "", w).replace("&gt;", ">").strip()) for t, w in W]
    return [(t, w) for t, w in W if w and not w.startswith("[")]

arq, uso = {}, defaultdict(list)
for l in Path(a.cortes).read_text("utf-8").splitlines():
    if m := re.match(r"FONTE (\w+) \| ([^|]+)", l): arq[m[1]] = m[2].strip()
    elif m := re.match(r"(\w+) ([\d:.]+)-([\d:.]+)", l): uso[m[1]].append((seg(m[2]), seg(m[3])))
for f, p in arq.items():
    nome = re.sub(r"-4k$", "", Path(p).stem); v = sorted(Path(a.originais).rglob(f"{nome}*.vtt")); U = sorted(uso[f])
    dur = float(sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout or 0)
    W = palavras(v[0]) if v else []; dentro = lambda t: any(i <= t <= e for i, e in U); u = sum(e-i for i, e in U)
    if not a.fonte:
        print(f"{f:3} dura {mm(dur):>6} | usado {mm(u):>6} {100*u/dur if dur else 0:3.0f}% | fala usada {100*sum(dentro(t) for t, _ in W)/len(W) if W else 0:3.0f}%" + ("" if W else " (sem legenda)"))
    elif f == a.fonte:
        for i, e in U:
            antes = " ".join(w for t, w in W if i-a.janela <= t < i and not dentro(t)); depois = " ".join(w for t, w in W if e < t <= e+a.janela and not dentro(t))
            fala = " ".join(w for t, w in W if i <= t <= e)
            print(f"\n{f} {mm(i)}-{mm(e)}\n  fora, antes:  {antes or '-'}\n  NO VÍDEO:     {fala or '-'}\n  fora, depois: {depois or '-'}")
