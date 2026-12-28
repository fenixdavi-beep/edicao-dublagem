# edicao-dublagem

Skill para agentes de IA (Claude Code e Codex) que editam e dublam vídeo em português do Brasil. Ela nasceu de um trabalho real: transformar mais de quatro horas de episódios sobre a construção de uma casa no México em vídeos dublados.

## Demonstração

[![Quadro da demonstração dublada](demo/capa.jpg)](demo/demonstracao-dublagem.mp4)

[Assistir ao trecho dublado, 1min24](demo/demonstracao-dublagem.mp4). São duas pessoas, com duas vozes sintéticas. O arquivo traz só as vozes: a música original é comercial e ficou de fora, junto com o som ambiente.

O vídeo completo, de 35 minutos, está no canal Pro Makers: [Uma casa no deserto do México | Parte 1](https://youtu.be/nF_l7O4xrKc).

## O que ela faz

- Manda ler todo o material e listar as histórias antes de decidir a duração ou o número de vídeos.
- Mostra a fala que ficou de fora em volta de cada corte, para não partir uma conversa no meio.
- Separa o que deve ser dublado, narrado ou deixado no som original.
- Mede a abertura da boca, encaixa a voz e avisa quando a frase precisa ser reescrita.
- Confere se cada frase dublada ficou com a voz da pessoa certa.
- Mantém a trilha original quando ela é boa e pode ser usada. Se for comercial, orienta a troca.

## Resultado medido na demonstração

| Medida | Resultado |
|---|---|
| Boca mexendo sem voz, nos quadros com rosto detectado | caiu de 25% para 11% |
| Frases com a voz da pessoa certa | 21 de 21 |
| Frases que precisaram de corte manual | 1 de 21 |

## Instalar

Copie a pasta `edicao-dublagem` para:

- Claude Code: `~/.claude/skills/`
- Codex: `~/.agents/skills/`

As instruções funcionam sozinhas. As ferramentas precisam de `ffmpeg` e Python; os pacotes estão em [references/dublagem.md](edicao-dublagem/references/dublagem.md). As vozes da demonstração foram feitas no ElevenLabs, serviço pago. A skill não grava voz por conta própria.

## Limites

- O desenho dos lábios continua no idioma original. A skill não altera o rosto de ninguém.
- Ela ainda não passou por um vídeo completo do começo ao fim.
- Foi testada só em Windows, com dublagem do inglês para o português.
- Medidas ajudam a achar erro, mas quem aprova a naturalidade da voz é uma pessoa.

## Créditos da demonstração

Imagens de ["I Bought Land & Built a House In Mexico (Start to Finish)"](https://www.youtube.com/watch?v=ZJ6JowtLsB0), do canal [Vanwives](https://www.youtube.com/channel/UCtf6aq_atnqF6shEam6m1sQ), publicado no YouTube com a [licença Creative Commons Atribuição](https://support.google.com/youtube/answer/2797468?hl=pt-BR).

O que mudou: trecho recortado, imagem reduzida, som original retirado, falas adaptadas para o português e dubladas com voz sintética. As autoras do vídeo não participaram desta versão nem a aprovaram.

## Licença

A skill, com suas instruções e ferramentas, usa a [licença MIT](LICENSE): pode usar, modificar e distribuir, inclusive comercialmente, mantendo o aviso de autoria.

A pasta `demo` fica fora da MIT. As imagens são do canal Vanwives e seguem a licença indicada nos créditos acima.
