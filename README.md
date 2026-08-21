# Quadro Vivo — Desenhe pra Agir

Projeto da disciplina Inteligência Artificial — Machine Learning aplicado com Teachable Machine.

**Dupla:** Pedro Augusto e José Gabriel Dâmaso

## Descrição

Uma checklist de tarefas controlada por desenho. O usuário desenha um símbolo
num canvas (✓, ✗ ou →) e um modelo de classificação de imagens, treinado no
[Teachable Machine](https://teachablemachine.withgoogle.com/) e exportado em
TensorFlow.js, reconhece o símbolo em tempo real. A partir da predição — sem
nenhum clique manual — a aplicação executa uma ação automática sobre a lista
de tarefas:

| Símbolo desenhado | Ação disparada automaticamente |
|---|---|
| ✓ Check | Marca a tarefa atual como concluída e avança para a próxima pendente |
| ✗ X | Remove a tarefa atual da lista |
| → Seta | Avança para a próxima tarefa, sem marcar como concluída |
| — Neutro | Nenhuma ação (classe de fundo, evita falso positivo) |

Só é considerada válida uma predição com confiança ≥ 80%, para evitar que
ruído no traço dispare ações indevidas.


## Classes treinadas

O modelo foi treinado no Teachable Machine (Image Project) com 4 classes:

- **check** — símbolo de "certo" desenhado
- **x** — símbolo de "errado" desenhado
- **seta** — seta apontando para a direita
- **neutro** — rabiscos aleatórios / traços sem padrão, usados como classe de
  fundo para reduzir falsos positivos

O dataset de treino foi gerado sinteticamente com um script Python
(`ferramentas/gerar_dataset.py`, incluso neste repositório) que desenha cada
símbolo com variações aleatórias de posição, tamanho, rotação e espessura de
traço, simulando desenhos feitos à mão.

Modelo publicado em:
`https://teachablemachine.withgoogle.com/models/DsQgR8lG-/`

## Tecnologias

- HTML5 Canvas (captura do desenho)
- [TensorFlow.js](https://www.tensorflow.org/js)
- [`@teachablemachine/image`](https://github.com/googlecreativelab/teachablemachine-community) (carregamento e inferência do modelo)
- JavaScript puro, sem framework — aplicação estática, sem back-end

## Como rodar localmente

Não há dependências para instalar: é uma aplicação estática (HTML + JS via CDN).


> Requer conexão com a internet (o modelo e as bibliotecas TF.js são
> carregados via CDN/URL do Teachable Machine).

## Estrutura do repositório

```
.
├── index.html                  # aplicação completa (canvas + modelo + ações)
├── README.md
└── ferramentas/
    └── gerar_dataset.py        # script usado para gerar as imagens de treino
```

## Limiar de confiança

O limiar de 80% e o cooldown de 1.4s entre ações estão configurados no topo
do `<script>` em `index.html` (`CONFIDENCE_THRESHOLD` e `ACTION_COOLDOWN_MS`),
caso seja necessário recalibrar após novos testes com o modelo.
