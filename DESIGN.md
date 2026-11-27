---
name: Daily Solutions
description: Vitrine discreta e direta de apps e ferramentas de um dev solo, em papel quente com um único acento terracota.
colors:
  terracotta: "#C84B28"
  terracotta-night: "#E8734A"
  paper: "#FAF8F5"
  paper-night: "#14161C"
  card: "#FFFFFF"
  card-night: "#1C1F27"
  band: "#F3EFE9"
  band-night: "#181B22"
  ink: "#1F2430"
  ink-night: "#ECEEF3"
  muted: "#5C6475"
  muted-night: "#A3AABB"
  line: "#E3DFD8"
  line-night: "#2E3340"
  blush: "#F6E4DD"
  blush-night: "#35241E"
typography:
  display:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "clamp(34px, 6.5vw, 56px)"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "27px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.015em"
  title:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "18px"
    fontWeight: 700
  body:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "13px"
    fontWeight: 400
rounded:
  sm: "6px"
  md: "10px"
  lg: "14px"
  pill: "99px"
spacing:
  xs: "6px"
  sm: "12px"
  md: "18px"
  lg: "28px"
  xl: "44px"
components:
  button-primary:
    backgroundColor: "{colors.terracotta}"
    textColor: "#FFFFFF"
    rounded: "{rounded.md}"
    padding: "11px 20px"
  button-off:
    backgroundColor: "transparent"
    textColor: "{colors.muted}"
    rounded: "{rounded.md}"
    padding: "11px 20px"
  card:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "20px"
  tag:
    backgroundColor: "{colors.blush}"
    textColor: "{colors.terracotta}"
    rounded: "{rounded.pill}"
    padding: "2px 10px"
---

# Design System: Daily Solutions

## Overview

**Creative North Star: "A Vitrine Discreta"**

Um balcão neutro onde os projetos falam por si. O site é papel quente, texto primeiro e um único acento terracota; nada compete com o que está exposto. O tom é direto e técnico: cada página responde a uma tarefa (baixar, aprender a usar, conferir a privacidade), sem enfeite nem promessa vazia.

A maciez vem dos detalhes, não da decoração: cantos de 10 a 14px, bordas finas e sombra suave. A fonte é a do sistema, o que mantém o site rápido e com cara de ferramenta, não de campanha. Há tema claro e escuro automáticos.

**Key Characteristics:**
- Papel quente e neutros azulados; um só acento, terracota.
- Fonte do sistema, títulos pesados com tracking negativo.
- Cartões brancos com borda fina e sombra difusa; faixas alternadas em tom de papel mais escuro.
- Coluna única de até 920px (políticas em 760px).
- Claro e escuro via `prefers-color-scheme`.

## Colors

Paleta restrita: neutros quentes no claro, azul-ardósia no escuro, e terracota como única voz.

### Primary
- **Terracota** (#C84B28; #E8734A no escuro): links, botão principal, sublinhado da navegação ativa, ícones de recursos, tags. Texto sobre ele é branco (#1A0C06 no escuro).

### Neutral
- **Papel** (#FAF8F5; #14161C no escuro): fundo da página.
- **Cartão** (#FFFFFF; #1C1F27): superfície dos cartões e do cabeçalho.
- **Faixa** (#F3EFE9; #181B22): seções alternadas, blocos de código.
- **Tinta** (#1F2430; #ECEEF3): texto principal.
- **Cinza-tinta** (#5C6475; #A3AABB): texto de apoio e navegação inativa.
- **Fio** (#E3DFD8; #2E3340): bordas e divisores.
- **Rubor** (#F6E4DD; #35241E): fundo de tags e brilho do herói.

### Named Rules
**The One Voice Rule.** Terracota é o único acento. Aparece em links, ação principal, estado ativo e ícones; nunca em fundos grandes nem em mais de uma cor ao lado de outra.

## Typography

**Display Font:** fonte do sistema (system-ui, -apple-system, Segoe UI, Roboto, sans-serif)
**Body Font:** a mesma
**Label/Mono Font:** monoespaçada padrão do navegador, só em `code` e `pre`

**Character:** uma única família em pesos 400 e 700; a hierarquia vem do tamanho e do tracking, não de pares de fontes.

### Hierarchy
- **Display** (700, clamp(34px, 6.5vw, 56px), 1.05, -0.03em): título do herói, máx. 22ch.
- **Headline** (700, 27px, 1.2): títulos de seção. Políticas usam 21px.
- **Title** (700, 18px): título de cartão e recurso.
- **Body** (400, 17px, 1.65): texto corrido; apoio em 16px com cor cinza-tinta; políticas limitadas a 68ch.
- **Label** (400, 13 a 15px): tags, links de cartão, rodapé.

### Named Rules
**The Single Family Rule.** Uma família do sistema; ênfase por peso e tamanho. Não importar fontes web.

## Layout

Coluna centrada de até 920px com gutter de 20px; páginas de política em 760px. Seções em blocos de 44px de respiro vertical, alternando fundo papel e faixa. Grades `auto-fit` com mínimo de 280px (cartões), 380px (recursos) e 200px (capturas), com folga de 18 a 28px. Abaixo de 640px o herói encurta, o relógio decorativo some e o cartão de app empilha. Cabeçalho fixo com navegação que quebra linha; seletor de idioma em pílula.

## Elevation & Depth

Híbrido discreto: no claro, cartões ficam acima do papel com sombra difusa e borda fina; no escuro a sombra some e a profundidade vem só do tom da superfície e da borda. O cabeçalho usa fundo semitransparente com desfoque.

### Shadow Vocabulary
- **Cartão** (`box-shadow: 0 1px 2px rgba(31,36,48,.06), 0 6px 20px rgba(31,36,48,.05)`): cartões e ícone de app; `none` no escuro.

### Named Rules
**The Quiet Lift Rule.** A sombra é ambiente, nunca estrutural nem resposta a hover.

## Shapes

Cantos macios e graduados: 6px (foco), 10px (botões e código), 14px (cartões e capturas), 15 a 20px (ícones de app), pílula de 99px (tags e seletor de idioma). Bordas de 1px; marcadores de conteúdo ausente usam borda tracejada de 1.5px.

## Components

### Buttons
- **Shape:** cantos de 10px, padding 11px 20px, peso 600.
- **Primary:** fundo terracota, texto branco.
- **Off ("Em breve"):** transparente, borda tracejada, texto cinza-tinta; indica ação ainda indisponível.
- **Focus:** contorno de 3px em terracota com 3px de afastamento.

### Cards / Containers
- **Corner Style:** 14px.
- **Background:** cartão, com borda de fio.
- **Shadow Strategy:** sombra de cartão (ver Elevation).
- **Internal Padding:** 20px, espaçamento interno de 8px; cartão de app em linha com ícone de 64px.

### Chips
- **Style:** pílula em rubor com texto terracota, 13px.

### Navigation
- Links em cinza-tinta sem sublinhado; hover em tinta; página atual com sublinhado de 2px em terracota. O seletor de idioma é uma pílula com borda. Quebra de linha no celular.

### Recursos
- Ícone de traço de 26px em terracota ao lado de título de 18px e descrição em cinza-tinta; em grade de duas colunas.

## Do's and Don'ts

### Do:
- **Do** manter terracota como único acento e usá-lo com parcimônia.
- **Do** usar cantos de 10 a 14px, bordas de 1px e a sombra difusa de cartão.
- **Do** ligar toda cor a uma variável e dar o par escuro de cada uma.
- **Do** manter o foco visível: contorno de 3px em terracota.
- **Do** sinalizar conteúdo ausente com marcador tracejado em vez de inventá-lo.

### Don't:
- **Don't** adicionar fontes web, gradientes decorativos nem uma segunda cor de acento.
- **Don't** usar sombra no tema escuro; use tom e borda.
- **Don't** fabricar capturas, números ou depoimentos.
- **Don't** passar de 920px de largura de conteúdo nem de 68ch em texto corrido.
