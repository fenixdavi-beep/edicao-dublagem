---
name: edicao-dublagem
description: Use SEMPRE, antes de começar, em qualquer trabalho com vídeo, em qualquer pasta ou projeto, mesmo que o pedido seja pequeno e não cite a skill - editar, cortar, juntar, montar, resumir, dividir em série, analisar material bruto ou episódios, dublar, traduzir falas, narrar, legendar, sincronizar voz e boca, escolher vozes, mexer em trilha, música ou som, revisar ou exportar vídeo.
---

# Edição e dublagem de material pronto

Vale para qualquer obra e qualquer projeto. Nasceu da casa no México, 28/12/2026, que aparece aqui só como exemplo. Lá, 4h11 de episódios viraram uns 32 minutos dentro de um vídeo de 38, e a cena mais forte perdeu o sentido por um corte de 10 segundos. A dublagem só foi aprovada na terceira versão.

Se o projeto tiver receita própria, siga-a no resto; esta skill manda em aproveitamento, dublagem e trilha. Nos comandos, `SKILL` é a pasta deste arquivo. Os exemplos não passam vozes, tempos nem licença para a obra nova. Marcas: **[dono do canal]** é critério de quem encomendou os vídeos, **[medido]** é resultado de um trabalho nosso e serve de referência, não de limite, **[proposta]** ainda não foi aprovado por ele.

## Tamanho do pedido

Use só a parte que o pedido precisa. Não transforme um corte simples em projeto.

| Pedido | O que usar |
|---|---|
| Cortar, juntar, exportar, ajustar som | Seção 2 (o que é dito em volta do corte) e a conferência no fim |
| Legendar ou traduzir falas | Seções 2 e 3 |
| Dublar | Seções 3 e 4, com a referência de dublagem |
| Trocar ou manter música | Seção 5 |
| Resumir, montar ou dividir em série | Tudo, na ordem |

Em qualquer tamanho: preserve o original, salve com nome novo, confira duração, imagem, som e emendas do arquivo final, e diga o que não foi conferido. Se o vídeo for do próprio usuário, pule a parte de direitos sobre a imagem, mas confira a música.

## 1. Entender o material antes de escolher a duração

1. Descubra o que é cada original: bruto, episódio editado ou resumo. Episódio editado já passou por uma seleção. Cortá-lo como se fosse bruto joga história fora.
2. Leia a transcrição **inteira** de cada original, na ordem, e veja as folhas de quadros. Resumo do vídeo principal não substitui os episódios.
3. Liste as histórias: quem quer o quê, o que impede, onde vira, como termina. Cada cena boa entra em uma delas com minuto de início e fim.
4. **Só então** decida quantos vídeos. Uma virada forte com começo, meio e fim próprios pede vídeo próprio. Não parta de uma duração para depois espremer o material.
5. Mostre ao usuário, antes de montar: quanto há de material, as histórias, a divisão sugerida e **o que ficará de fora**.

Em série, cada vídeo se resolve sozinho e situa quem chegou agora. Não publique um resumo que entregue o final dos outros. Faça e publique um, veja a reação, depois gaste nos demais [proposta].

**Pronto quando** cada cena forte estiver em um vídeo ou em uma lista de descartes com motivo.

## 2. Escolher e cortar

- **A cena vale inteira:** situação, fala, reação e motivo. Antes de fechar um corte, leia o que é dito logo antes e logo depois.
- Saem propaganda, pedido de inscrição, repetição e conversa sem função. "Ficou longo" não é motivo para tirar uma explicação.
- Depois da decupagem, rode o verificador. O resumo mostra quanto de cada fonte entrou; `--cortes` mostra a fala que ficou de fora em volta de cada corte:

```
python -X utf8 SKILL/scripts/aproveitamento.py CORTES.txt PASTA_DOS_ORIGINAIS
python -X utf8 SKILL/scripts/aproveitamento.py CORTES.txt PASTA_DOS_ORIGINAIS --cortes E5
```

`CORTES.txt` tem linhas `FONTE E1 | video.mp4` e `E1 1:42-1:50`. Percentual baixo não é erro, é pergunta: o que ficou fora e por quê? A legenda automática erra; na dúvida, vale o som.

## 3. Dublar, narrar ou deixar

Critério do usuário: mais ênfase na dublagem, explicações inteiras, narração só onde for necessária [dono do canal].

| O que há na cena | O que fazer |
|---|---|
| Explicação, história, conversa | Dublar inteira |
| Fala curta que faz a cena ("Fui demitida.") | Dublar |
| Riso, grito, comemoração que se entende | Deixar o som original |
| "É", "tá bom", "boa" | Tirar da legenda e da dublagem |
| Falta contexto que ninguém diz: tempo, motivo, salto | Narrar |
| A narração repete a tela ou a fala | Cortar a narração |
| Trabalhador ou terceiro falando outra língua | Som original com legenda [proposta] |

Corte pela função, nunca por cota de frases. Leia só as falas e a narração, sem imagem: a história se entende?

## 4. Dublar

Leia [references/dublagem.md](references/dublagem.md) antes de escrever a primeira fala. A ordem não muda, porque cada etapa evita gastar créditos na seguinte:

1. Marcar **quem fala** em cada frase, pelo som. Quem aparece na tela pode não ser quem fala.
2. Escolher vozes diferentes entre si e obter o sim do usuário pelo ouvido.
3. Escrever a adaptação no fôlego da boca.
4. Ensaiar com voz grátis, só para medir o tempo.
5. Orçamento exato e sim do usuário.
6. Gravar **por cena**, começando pela conversa mais difícil. O bloco seguinte espera a conferência deste.
7. Conferir: palavras, dono da voz, boca, volume. Depois o vídeo inteiro.

## 5. Trilha

**Se a trilha original é boa, ela fica. Só troca se houver direito autoral no caminho** [dono do canal]. Portanto a primeira pergunta é de quem é a música:

1. Leia a descrição de cada original e procure banco de música, artista e código de licença.
2. **Do próprio autor do vídeo, ou com licença livre conferida:** mantenha e dê o crédito.
3. **Comercial** (Musicbed, Epidemic, Artlist e parecidos): a licença é de quem comprou. O selo Creative Commons do vídeo não a repassa. Troque.
4. **Sem identificação:** não conclua nada pelo silêncio. Avise o usuário e trate como pendente.

Exemplo, casa no México: as nove descrições creditam a Musicbed, então **cai na exceção e precisa trocar**. Os [termos dela](https://www.musicbed.com/license-terms) tratam a licença como de um só licenciado e sem transferência.

Não ter aviso do YouTube não prova que a música é livre: reivindicação pode aparecer depois. O envio em modo privado, para ver a verificação antes de publicar, também precisa do sim do usuário.

Ao trocar:
- Preserve a **função** da trilha original em cada cena: onde entra, onde cala, que clima dá.
- Clima acompanha a emoção da cena. Triste só em momento triste [dono do canal].
- Separar a voz com o Demucs deixa música e barulho de obra **juntos** no fundo. Tirar a música leva o barulho embora: use trechos sem música ou refaça o ambiente com efeitos.
- Na fala a música baixa; no momento mais forte, pode sumir.

## 6. Direitos e originalidade

- Confira a licença de cada vídeo e guarde a data. Dê crédito na descrição.
- Permissão não resolve sozinha a monetização: o YouTube avalia [conteúdo reutilizado](https://support.google.com/youtube/answer/1311392?hl=pt-BR) mesmo quando o autor autorizou. Episódio inteiro só com voz trocada é o caso fraco. História reorganizada, contexto e edição próprios fortalecem.
- Não clone a voz de pessoas reais nem altere rosto ou boca delas. Informe na descrição que há dublagem e voz sintética.

## 7. Antes de mostrar ao usuário

- [ ] Verificador de aproveitamento lido, sem cena forte cortada no meio
- [ ] Verificador de vozes sem frase pendente
- [ ] Cada frase transcrita e igual ao texto, sem sílaba da vizinha
- [ ] Trilha com origem e licença anotadas, inclusive a original
- [ ] Vídeo inteiro visto em folhas, com emendas conferidas
- [ ] Dito com clareza o que foi medido, o que foi ouvido e **o que ninguém ouviu**

Programa mede tempo, texto e semelhança. Naturalidade é o ouvido do usuário que decide, e ele vale mais que a nota de qualquer IA.

## Skills irmãs

`editing-montage` para ritmo e ordem dos planos · `voice-direction` para emoção e marcações no ElevenLabs · `roteiro-documentario` para a narração · `humanizer` no texto final. Se alguma não estiver instalada, siga sem ela.

Aprendeu algo novo com o usuário? Corrija aqui, na etapa certa.
