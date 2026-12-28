"""Confere, frase por frase, se a voz da dublagem é da mesma pessoa que fala no original.
Precisa de speechbrain e torch. python -X utf8 quem_fala.py FALAS.json ORIGINAL_SO_VOZ.wav DUBLAGEM_SO_VOZ.wav PASTA_MODELO [ATRASO]
FALAS.json: [[quem, camera(1/0), início, fim, texto], ...] nos segundos da dublagem. ATRASO: segundo do original onde a dublagem começa.
A referência de cada pessoa são as falas dela diante da câmera, sem a frase testada: confira o rosto delas em quadro antes de rodar.
Frase curta dá medida fraca: confira também na imagem. Nada aqui diz se a voz soa bem."""
import json, subprocess as sp, sys
import numpy as np, torch
from speechbrain.inference.speaker import EncoderClassifier
from speechbrain.utils.fetching import LocalStrategy
F = json.load(open(sys.argv[1], encoding="utf8")); atraso = float(sys.argv[5]) if len(sys.argv) > 5 else 0
m = EncoderClassifier.from_hparams("speechbrain/spkrec-ecapa-voxceleb", savedir=sys.argv[4], local_strategy=LocalStrategy.COPY)
le = lambda f, a: np.frombuffer(sp.run(["ffmpeg", "-v", "error", "-ss", str(a), "-i", f, "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").copy()
emb = lambda x: torch.nn.functional.normalize(m.encode_batch(torch.tensor(x)[None]).squeeze(), dim=0)
X = {"original": le(sys.argv[2], atraso), "dublagem": le(sys.argv[3], 0)}; Q = sorted({l[0] for l in F}); erros = 0
parte = lambda x, l: x[int(l[2]*16000):int(l[3]*16000)]
print("  n quem   dura | " + " | ".join(f"{k}: " + " ".join(Q) for k in X))
for i, l in enumerate(F):
    r = {}
    for k, x in X.items():
        e = emb(parte(x, l)); r[k] = {}
        for q in Q:
            ref = [parte(x, o) for j, o in enumerate(F) if j != i and o[0] == q and o[1]]
            r[k][q] = float(e @ emb(np.concatenate(ref))) if ref else float("nan")
    ok = all(max(v, key=lambda q: -9 if v[q] != v[q] else v[q]) == l[0] for v in r.values()); erros += not ok
    print(f"{i:3d} {l[0]:5} {l[3]-l[2]:5.1f}s | " + " | ".join(" ".join(f"{v:5.2f}" for v in r[k].values()) for k in X) + ("  " if ok else "  <<< CONFERIR ") + f" {l[4][:45]}")
print(f"{len(F)} frases, {erros} para conferir")
