# Família Gambaro

Árvore familiar interativa do sobrenome Gambaro, de Noale, no Vêneto, até Minas Gerais e São Paulo. Cada pessoa, data e parentesco aponta para o documento de onde saiu: registros civis e de igreja, livros de imigração, jornais e livros antigos, com o texto lido e traduzido.

> **Mantenha este repositório privado.** Ele traz nomes de pessoas vivas e imagens de arquivos liberadas só para uso pessoal e de estudo. Veja [Fontes e direitos](#fontes-e-direitos).

## O que há no app

| Seção | O que mostra |
| --- | --- |
| Árvore | Linhas de vida no tempo, ou leque de antepassados. Um seletor troca de ramo. |
| Acervo | 80 documentos, 56 com imagem, com transcrição, tradução e link para a fonte. |
| Tempo | Os fatos em ordem, de 1060 a 1999. |
| Lugares | Mapa com 25 lugares e a rota da travessia. |
| História | A narrativa em capítulos, com notas numeradas e as perguntas em aberto. |

## Abrir

Não há instalação nem build. Na raiz do repositório:

```bash
python3 -m http.server 8791 --bind 127.0.0.1 --directory gambaro
```

Depois, abra <http://localhost:8791>. É preciso internet: o d3 e as fontes vêm de CDN.

## Pastas

```
gambaro/      o app: HTML, CSS e JavaScript puros
  app.js        interface e desenho da árvore, do tempo e do mapa
  dados.js      dados do app (gerado)
  mapa.js       contornos do mapa
  gambaro.ged   a árvore em GEDCOM 5.5.1, para outros programas (gerado)
  img/          imagens dos documentos; r/ e t/ guardam recortes e miniaturas
geradores/    os dados de origem e os scripts em Python
pesquisa/     a pesquisa em Markdown: árvore, fontes, buscas e perguntas (gerado)
```

## Mudar os dados

Edite os arquivos de `geradores/`, nunca `dados.js`, `gambaro.ged` ou `pesquisa/`, que são reescritos a cada geração.

| Para mudar | Edite |
| --- | --- |
| Pessoas da família e parentescos | `base.py` |
| Documentos e transcrições | `acervo.py`, `contexto.py`, `hosp.py` |
| Outras famílias Gambaro | `moniego.py`, `imig.py`, `familias.py` |
| História, linha do tempo e perguntas | `narrativa.py` |
| Lugares e rotas | `lugares.py` |
| Registro das buscas | `registro.py` |

Para gerar de novo, com Python 3.9 ou mais recente:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python geradores/monta.py geradores gambaro
.venv/bin/python geradores/vault.py geradores pesquisa
```

`monta.py` confere os dados antes de gravar. Se um documento, lugar ou pessoa citado não existir, ele lista os erros e não gera nada.

Um documento novo da família também precisa entrar na lista `FAMILIA`, em `monta.py`. Sem isso, ele aparece no grupo errado do Acervo.

`imagens.py`, `recorta.py` e `fixture.py` ficam como registro de como as imagens foram preparadas e o app foi testado. Os dois primeiros dependem dos arquivos originais, que não estão aqui.

## Graus de prova

| `nivel` | Significado |
| --- | --- |
| 3 | Comprovado por documento |
| 2 | Provável |
| 1 | Hipótese |
| 0 | Informado pela família |

O parentesco tem grau próprio, em `eloPais`: `1` é hipótese, `2` é provável, e sem o campo o documento dá os pais.

Pessoas vivas aparecem só com o nome, sem datas nem fatos.

## Estado da pesquisa

A linha direta chega a Giuseppe Gambaro e Maria Teresa Celi, de Noale, pais de Giovanni, nascido em 1828.

Dois elos dela ainda são prováveis:

- **João Gâmbaro** e os pais, Raimondo e Eugenia. O registro de Pádua de 1911 bate em nome, dia e cidade com uma árvore on-line. Falta um papel brasileiro que confirme.
- **Geralda Mendonça** e os pais. O batismo de 1916 bate em dia, cidade e pais, mas a árvore on-line diz 1917.

As perguntas em aberto estão em [pesquisa/Open_Questions.md](pesquisa/Open_Questions.md), e as buscas já feitas, com e sem resultado, em [pesquisa/Research_Log.md](pesquisa/Research_Log.md).

## Fontes e direitos

- **Portale Antenati** (Ministero della Cultura, Itália): imagens para uso pessoal e de estudo, com citação da fonte.
- **FamilySearch**: só transcrição e link. As imagens não estão no repositório.
- **Museu da Imigração, Arquivo Público Mineiro, jornais e livros**: a referência e o link estão na ficha de cada documento.

Para tornar o repositório público, seria preciso antes tirar `gambaro/img/` ou conferir a licença de cada imagem, e retirar os nomes das pessoas vivas. Este repositório não concede licença de reuso.

O método segue o de [autoresearch-genealogy](https://github.com/mattprusak/autoresearch-genealogy).
