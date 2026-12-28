# Dublagem: como fazer e o que já deu errado

As ferramentas estão em `SKILL/scripts/` e servem para qualquer obra. Trabalhe numa pasta por trecho:

```
PY  -X utf8 SKILL/scripts/dublar.py boca VIDEO.mp4 face_landmarker.task
PY2 -X utf8 SKILL/scripts/dublar.py cortar   FALAS.json PASTA_VOZ
PY2 -X utf8 SKILL/scripts/dublar.py provar   FALAS.json PASTA_VOZ
PY2 -X utf8 SKILL/scripts/dublar.py encaixar FALAS.json PASTA_VOZ --total SEGUNDOS --boca boca.json
```

`FALAS.json` é `[[quem, camera 1/0, início, fim, texto], ...]`; `PASTA_VOZ` tem uma leitura por pessoa, `QUEM.mp3`. Precisa de `ffmpeg` e do modelo [face_landmarker.task](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker), baixado à parte. `PY` é um ambiente Python com `opencv-python mediapipe numpy`, e `PY2`, outro com `faster-whisper speechbrain torch demucs numpy`; os modelos de transcrição e de voz são baixados no primeiro uso.

## 1. Quem fala

- Separe a voz do original com o Demucs (`-m demucs`).
- Marque como referência as falas em que o **rosto da pessoa está na tela e a boca acompanha**. Depois compare cada frase com essas referências.
- Narração em off: a pessoa na imagem pode ser outra. No México, a morena aparecia no trepa-trepa e quem narrava era a loira.
- Fala curta engana a medida. "Chique!" tinha 0,7 s e só a imagem (a mão atrás da câmera) decidiu.
- Risada, sobreposição e terceiros recebem marca própria, não o nome da pessoa mais próxima.

## 2. Vozes

- Meta: duas pessoas reconhecíveis na hora, com voz natural. Imitar as originais não é preciso [dono do canal].
- Compare as amostras **entre si**, não só com o original, e mande duplas para ele ouvir.
- **Nunca mude o tom de uma voz** para diferenciá-la. Deu "Alvin e os Esquilos".
- Amostra não garante resultado: a dupla aprovada media 0,14 de semelhança nas amostras e 0,33 na gravação. A reprovada, 0,42 [medido]. Meça de novo depois de gravar.
- Mantenha a mesma voz por pessoa em toda a série.

## 3. Texto

- Traduza a intenção, com humor brasileiro, sem mudar fato, número nem sentimento.
- Quando a boca aparece, a frase precisa ocupar o fôlego inteiro da original: começar, pausar e terminar junto. Se sobra ou falta, **reescreva**, não acelere.
- Em off, a velocidade natural manda.
- Números por extenso na conversa ("uns nove centímetros"), unidades brasileiras.

## 4. Sincronia

- Tempo da transcrição automática erra até 0,5 s [medido]. Use a abertura da boca quadro a quadro (`dublar.py boca`) e o som original.
- `dublar.py encaixar` serve para o ensaio com voz grátis e para a gravação. Usa velocidade entre 0,87 e 1,15 [medido] e avisa quando a frase precisa ser reescrita.
- Boca mexendo sem voz caiu de 25% para 11%, e a versão com 11% foi aprovada [medido]. Só conta quadros com rosto detectado.
- O desenho dos lábios continua no inglês. Diga isso; não prometa boca perfeita.

## 5. Gravação e corte

- Peça o orçamento antes. Marcações de emoção entre colchetes também são cobradas.
- Grave por cena: frase solta perde a emoção; tudo de uma vez deixa o erro para o fim. Regrave só a frase ruim e **não gere de novo o que já serve**.
- O corte automático pode jogar o fim de uma palavra na frase seguinte ("surpre" + "sa"). `cortar` acha as emendas e `provar` transcreve cada frase isolada. Corrija à mão, em `cortes.json`, o que divergir. Na v3 do México, uma das 21 precisou.
- Palavra estranha na transcrição é suspeita, não prova: peça escuta.

## 6. Conferência

```
PY2 -X utf8 SKILL/scripts/quem_fala.py FALAS.json ORIGINAL_SO_VOZ.wav DUBLAGEM_SO_VOZ.wav PASTA_DO_MODELO ATRASO
```

- Rode sobre a voz já montada, não sobre as amostras. No teste, 21 de 21 frases com o dono certo.
- Codex ouve arquivo curto se o pedido mandar abrir o WAV de verdade. Ele já chamou de "bem diferentes" duas vozes que o usuário achou iguais: a opinião dele não aprova voz.
- Volume da mistura no México: perto de −15 LUFS, pico abaixo de −0,9 dB [medido].
- Confira se sobrou inglês no fundo e se há eco, respiro cortado ou salto de volume entre blocos.

## Dublagem automática do ElevenLabs

Existe, separa pessoas e tenta manter a voz de cada uma. Não usamos: o usuário quer adaptação livre e vozes escolhidas, ela imita a voz de pessoas reais, e a edição do texto depende do plano empresarial, segundo a skill oficial `elevenlabs:dubbing`. Não foi testada por nós.
