# Busca CEP - Paraíso

Sistema web de consulta de CEPs da cidade de Paraíso - TO.

## 🚀 Funcionalidades

- Busca em tempo real por logradouro ou bairro
- Filtro que ignora acentos e maiúsculas/minúsculas
- Interface responsiva (mobile, tablet, desktop)
- Design profissional e moderno
- Contador de resultados

## 🛠️ Tecnologias

- HTML5
- JavaScript (Vanilla)
- Tailwind CSS
- Google Fonts (Roboto)

## 📦 Como usar

1. Clone o repositório
2. Abra o arquivo `index.html` no navegador
3. Digite o nome de uma rua ou bairro para buscar

## 🌐 Deploy

Os arquivos são estáticos e os caminhos são relativos (`ceps_paraiso.js`). A mesma versão funciona na raiz da Vercel e em [https://maikdouglasoficial.github.io/busca-cep-pso/](https://maikdouglasoficial.github.io/busca-cep-pso/).

Para o GitHub Pages, no repositório: **Settings → Pages → Build and deployment → Source: Deploy from a branch**, branch **main**, pasta **/ (root)**. O arquivo `.nojekyll` impede o Jekyll de processar o site.

Também pode ser publicado na Vercel ou no Netlify, sem passo de build.

## 📋 Base de CEPs

A lista sai da planilha **CEP PARAÍSO.xlsx** (aba `exportarLogradouro`), exportação DNE dos Correios de **30/06/2025, 17:28** (uf=TO, localidade 9902). O arquivo original está em `data/ceps-paraiso-fonte.xlsx`.

[Planilha no Google Drive](https://docs.google.com/spreadsheets/d/1UVpOFsc-Ns6jukn1XIoHdxvY8JXAAqj3/htmlview)

Para gerar `ceps_paraiso.js` de novo:

```bash
python3 scripts/gerar-ceps.py
```

## 📄 Licença

MIT
