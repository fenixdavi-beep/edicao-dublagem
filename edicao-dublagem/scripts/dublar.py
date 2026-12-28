"""Ferramentas de dublagem para qualquer obra. Rode dentro da pasta do trecho.
  dublar.py boca     VIDEO.mp4 FACE_LANDMARKER.task [--ate SEG]      -> boca.json (precisa de cv2 e mediapipe)
  dublar.py cortar   FALAS.json PASTA_VOZ [--modelo small]           -> PASTA_VOZ/cortes.json (precisa de faster_whisper)
  dublar.py provar   FALAS.json PASTA_VOZ [--modelo small]           transcreve cada frase isolada
  dublar.py encaixar FALAS.json PASTA_VOZ --total SEG [--boca boca.json]  -> PASTA_VOZ/voz.wav
FALAS.json: [[quem, camera(1/0), início, fim, texto], ...]. PASTA_VOZ tem uma leitura por pessoa: QUEM.mp3, na ordem das falas dela.
Mudou corte à mão em cortes.json? Rode de novo só provar e encaixar. Nada aqui gasta créditos nem altera o rosto de ninguém."""
import argparse, difflib, json, re, subprocess as sp
from pathlib import Path
import numpy as np
R = 48000

def pcm(f, af="anull", *pre, r=R):
    return np.frombuffer(sp.run(["ffmpeg", "-v", "error", *pre, "-i", str(f), "-af", af, "-ar", str(r), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").copy()

def env(f, a, d):
    x = pcm(f, "highpass=f=120", "-ss", str(a), "-t", str(d), r=16000)
    return 20*np.log10(np.array([np.sqrt((x[i:i+320]**2).mean()) for i in range(0, len(x)-320, 160)])+1e-6)

def seg(e, lim, pausa=.12, mini=.08):
    S = []; i = 0
    while i < len(e):
        if e[i] > lim:
            j = i
            while j < len(e) and e[j:j+int(pausa*100)].max(initial=-99) > lim: j += 1
            if j-i >= mini*100: S.append((round(i/100, 2), round(j/100, 2)))
            i = j
        i += 1
    return S

def boca(a):
    import cv2, mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    d = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_buffer=Path(a.modelo_rosto).read_bytes()), num_faces=1, min_face_detection_confidence=.3, min_face_presence_confidence=.3))
    v = cv2.VideoCapture(a.video); fps = v.get(5); out = []; cx = None
    while not a.ate or len(out) < int(a.ate*fps):
        ok, q = v.read()
        if not ok: break
        q = cv2.cvtColor(q, cv2.COLOR_BGR2RGB); H, W = q.shape[:2]; s = min(360, H//2, W//2)
        for x, y in ([cx] if cx else [])+[(int(W*x), H//3) for x in (.5, .35, .65)]:
            x0 = min(max(x-s, 0), W-2*s); y0 = min(max(y-s, 0), H-2*s)
            r = d.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(q[y0:y0+2*s, x0:x0+2*s])))
            if r.face_landmarks:
                p = r.face_landmarks[0]; f = lambda i: np.array([p[i].x, p[i].y])*2*s
                cx = (int(p[1].x*2*s+x0), int(p[1].y*2*s+y0)); out.append([round(len(out)/fps, 3), round(float(np.linalg.norm(f(13)-f(14))/np.linalg.norm(f(10)-f(152))), 4)]); break
        else: cx = None; out.append([round(len(out)/fps, 3), None])
    json.dump(out, open("boca.json", "w")); print(len(out), "quadros; sem rosto:", sum(o[1] is None for o in out))

def cortar(a, F, P):
    from faster_whisper import WhisperModel
    m = WhisperModel(a.modelo, device="cpu", compute_type="int8", cpu_threads=8); pal = lambda t: re.findall(r"\w+", t.lower()); out = {}
    for q in sorted({l[0] for l in F}):
        f = P/f"{q}.mp3"; W = [(p, w.start, w.end) for s in m.transcribe(str(f), language="pt", beam_size=3, word_timestamps=True)[0] for w in s.words for p in pal(w.word)]
        x = pcm(f, r=16000); ref = [(p, i) for i, l in enumerate(F) if l[0] == q for p in pal(l[4])]; T = {}
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [r[0] for r in ref], [w[0] for w in W], autojunk=False).get_opcodes():
            if op != "equal": print(q, "difere:", [r[0] for r in ref[i1:i2]], [w[0] for w in W[j1:j2]])
            for k in range(i1, i2):
                if j2 > j1: T.setdefault(ref[k][1], []).append(W[min(j1+k-i1, j2-1)][1:])
        falta = {i for i, l in enumerate(F) if l[0] == q}-set(T)
        if falta: print("ATENÇÃO, frases não achadas:", sorted(falta))
        ids = sorted(T); e = np.array([np.sqrt((x[i:i+160]**2).mean()) for i in range(0, len(x)-160, 160)]); B = [0.]
        for i, j in zip(ids, ids[1:]):          # fronteira = ponto mais silencioso entre uma frase e a outra
            u, v = max(t[1] for t in T[i])-.12, min(t[0] for t in T[j])+.12; u = max(int(u*100), 0); v = max(int(v*100), u+3)
            B.append((u+int(np.convolve(e, np.ones(5)/5, "same")[u:v].argmin()))/100)
        B.append(len(x)/16000)
        for n, i in enumerate(ids): out[i] = [f"{q}.mp3", B[n], B[n+1]]
    json.dump(out, open(P/"cortes.json", "w")); print("cortes.json:", len(out), "de", len(F), "frases. Agora rode provar.")

def provar(a, F, P):
    from faster_whisper import WhisperModel
    C = json.load(open(P/"cortes.json")); m = WhisperModel(a.modelo, device="cpu", compute_type="int8", cpu_threads=8)
    for i, l in enumerate(F):
        g, u, v = C[str(i)]; x = pcm(P/Path(g).name, "anull", "-ss", str(u), "-t", str(v-u), r=16000)
        print(f"{i:3d} {l[0]} texto: {l[4]}\n      ouvido: "+" ".join(s.text.strip() for s in m.transcribe(np.pad(x, 8000), language="pt", beam_size=2)[0]))

def encaixar(a, F, P):
    C = json.load(open(P/"cortes.json")); y = np.zeros(round(a.total*R), np.float32)
    lufs = lambda f: float(re.findall(r"I:\s+(-?[\d.]+) LUFS", sp.run(["ffmpeg", "-hide_banner", "-i", str(f), "-af", "ebur128", "-f", "null", "-"], capture_output=True).stderr.decode("utf8", "replace"))[-1])
    G = {q: -17-lufs(P/f"{q}.mp3") for q in {l[0] for l in F}}
    def fade(x, n=240): x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
    for i, (q, cam, ini, fim, t) in enumerate(F):
        g, u, v = C[str(i)]; f = P/Path(g).name; x0 = pcm(f, "anull", "-ss", str(u), "-t", str(v-u)); S = seg(env(f, u, v-u), -45); vaga = fim-ini
        x = x0[int(max(0, S[0][0]-.02)*R):int(min(v-u, S[-1][1]+.05)*R)]
        if cam and len(x)/R/vaga > 1.10:        # antes de acelerar, encurta as pausas internas
            x = np.concatenate([fade(x0[int((max(0, s-.02) if k == 0 else s-.06)*R):int((e+.05 if k == len(S)-1 else e+.06)*R)].copy()) for k, (s, e) in enumerate(S)])
        x = fade(x.copy()); d = len(x)/R; at = min(max(d/vaga, .87), 1.15) if cam else min(max(d/vaga, 1), 1.12); x.tofile(P/"t.f32")
        sala = ",aecho=0.9:0.5:23|41:0.10|0.06" if cam else ""
        x = pcm(P/"t.f32", f"atempo={at:.4f},volume={G[q]:.2f}dB,alimiter=limit=0.8:level=false{sala}", "-f", "f32le", "-ar", str(R), "-ac", "1")
        k = round(ini*R); x = x[:len(y)-k]; y[k:k+len(x)] += x
        aviso = " SOBRA: reescreva mais curta" if d/at > vaga+.06 else " FALTA: reescreva mais longa" if cam and d/at < vaga-.15 else ""
        print(f"{i:3d} {q} {ini:6.2f} fala {d/at:.2f} vaga {vaga:.2f} x{at:.2f}{aviso}")
    (P/"t.f32").unlink(); y.tofile(P/"voz.f32"); sp.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", str(P/"voz.f32"), str(P/"voz.wav")], check=True); (P/"voz.f32").unlink()
    if a.boca:
        fim = max(l[3] for l in F if l[1]); b = [(t, m) for t, m in json.load(open(a.boca)) if m is not None and t < fim]; T, A = [t for t, _ in b], np.array([m for _, m in b])
        mov = np.array([np.ptp(A[max(0, i-3):i+4]) for i in range(len(A))]) > .025; S = seg(env(P/"voz.wav", 0, fim+.5), -42); s = np.array([any(p <= t <= q for p, q in S) for t in T])
        print(f"boca mexendo sem voz: {100*(mov & ~s).sum()/mov.sum():.0f}% (só quadros com rosto)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sb = ap.add_subparsers(dest="c", required=True)
    s = sb.add_parser("boca"); s.add_argument("video"); s.add_argument("modelo_rosto"); s.add_argument("--ate", type=float)
    for n in ("cortar", "provar", "encaixar"):
        s = sb.add_parser(n); s.add_argument("falas"); s.add_argument("pasta")
        if n == "encaixar": s.add_argument("--total", type=float, required=True); s.add_argument("--boca")
        else: s.add_argument("--modelo", default="small")
    a = ap.parse_args()
    if a.c == "boca": boca(a)
    else: {"cortar": cortar, "provar": provar, "encaixar": encaixar}[a.c](a, json.load(open(a.falas, encoding="utf8")), Path(a.pasta))
