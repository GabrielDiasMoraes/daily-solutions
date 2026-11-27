---
name: Daily Solutions
description: Vitrine discreta e direta de apps e ferramentas de um dev solo, com as cores do sol da marca sobre papel creme.
colors:
  sun: "#F9B233"
  sun-ink: "#2B2200"
  amber-link: "#8A5400"
  amber-link-night: "#FFC85A"
  paper: "#FFFCF3"
  paper-night: "#1A1916"
  card: "#FFFFFF"
  card-night: "#23211C"
  band: "#FFF4D1"
  band-night: "#1F1D18"
  ink: "#35342F"
  ink-night: "#F3EFE2"
  muted: "#6B675C"
  muted-night: "#B3AD9C"
  line: "#EBE0BE"
  line-night: "#3A372E"
  glow: "#FFEDB0"
  glow-night: "#3A2F12"
typography:
  display:
    fontFamily: "Times New Roman, Liberation Serif, Tinos, Times, serif"
    fontSize: "clamp(34px, 6.5vw, 56px)"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Times New Roman, Liberation Serif, Tinos, Times, serif"
    fontSize: "27px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.015em"
  title:
    fontFamily: "Times New Roman, Liberation Serif, Tinos, Times, serif"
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
    backgroundColor: "{colors.sun}"
    textColor: "{colors.sun-ink}"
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
    backgroundColor: "{colors.glow}"
    textColor: "{colors.amber-link}"
    rounded: "{rounded.pill}"
    padding: "2px 10px"
---

# Design System: Daily Solutions

## Overview

**Creative North Star: "A Vitrine Discreta"**

Um balcão neutro onde os projetos falam por si. O site é papel creme, texto primeiro e o amarelo-laranja do sol da marca como único acento; nada compete com o que está exposto. O tom é direto e técnico: cada página responde a uma tarefa (baixar, aprender a usar, conferir a privacidade), sem enfeite nem promessa vazia.

A maciez vem dos detalhes, não da decoração: cantos de 10 a 14px, bordas finas e sombra suave. Os títulos e o nome da marca usam a mesma fonte serifada do logotipo "Daily Solutions"; o corpo fica na fonte do sistema, para leitura rápida e leve. Há tema claro e escuro automáticos.

**Key Characteristics:**
- Papel creme, cinza-carvão do "D" do logo e um só acento, o sol (#F9B233).
- Títulos e marca em serifa (a do logo); corpo na fonte do sistema.
- Cartões brancos com borda fina e sombra difusa; faixas alternadas em tom de papel mais escuro.
- Coluna única de até 920px (políticas em 760px).
- Claro e escuro via `prefers-color-scheme`.

## Colors

Paleta tirada do logo: o sol amarelo-laranja, o carvão do "D" e papel creme. No escuro, carvão quente com o mesmo sol.

### Primary
- **Sol** (#F9B233): preenchimentos de ação (botão principal) e acento do logo. Texto sobre ele é carvão (#2B2200), nunca branco.
- **Âmbar de texto** (#8A5400; #FFC85A no escuro): links, tags, ícones de recurso e sublinhado da navegação ativa. É o sol escurecido para passar de 4,5:1 sobre o papel.

### Neutral
- **Papel** (#FFFCF3; #1A1916 no escuro): fundo da página.
- **Cartão** (#FFFFFF; #23211C): superfície dos cartões e do cabeçalho.
- **Faixa** (#FFF4D1; #1F1D18): seções alternadas e blocos de código.
- **Carvão** (#35342F; #F3EFE2): texto principal, na cor do "D" do logo.
- **Cinza-carvão** (#6B675C; #B3AD9C): texto de apoio e navegação inativa.
- **Fio** (#EBE0BE; #3A372E): bordas e divisores.
- **Brilho** (#FFEDB0; #3A2F12): fundo de tags e halo do herói.

### Named Rules
**The One Sun Rule.** O sol é o único acento. Amarelo-laranja só em preenchimentos pequenos (botão, tag); como texto, ícone ou linha, use o âmbar escurecido. Nunca amarelo claro sobre papel claro.

## Typography

**Display Font:** serifa tipo Times, a do logo ("Times New Roman", "Liberation Serif", Tinos, Times, serif)
**Body Font:** fonte do sistema (system-ui, -apple-system, Segoe UI, Roboto, sans-serif)
**Label/Mono Font:** monoespaçada padrão do navegador, só em `code` e `pre`

**Character:** a serifa dos títulos ecoa o logotipo; o corpo sem serifa mantém a leitura limpa. Dois papéis fixos, sem terceira família.

### Hierarchy
- **Display** (700, clamp(34px, 6.5vw, 56px), 1.05, -0.03em): título do herói, máx. 22ch.
- **Headline** (700, 27px, 1.2): títulos de seção. Políticas usam 21px.
- **Title** (700, 18px): título de cartão e recurso.
- **Body** (400, 17px, 1.65): texto corrido; apoio em 16px com cor cinza-tinta; políticas limitadas a 68ch.
- **Label** (400, 13 a 15px): tags, links de cartão, rodapé.

### Named Rules
**The Logo Serif Rule.** Títulos e a marca usam a serifa do logotipo; o resto fica no sistema. Não importar fontes web.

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
- **Primary:** fundo sol (#F9B233), texto carvão (#2B2200).
- **Off ("Em breve"):** transparente, borda tracejada, texto cinza-tinta; indica ação ainda indisponível.
- **Focus:** contorno de 3px em âmbar com 3px de afastamento.

### Cards / Containers
- **Corner Style:** 14px.
- **Background:** cartão, com borda de fio.
- **Shadow Strategy:** sombra de cartão (ver Elevation).
- **Internal Padding:** 20px, espaçamento interno de 8px; cartão de app em linha com ícone de 64px.

### Chips
- **Style:** pílula em brilho (#FFEDB0) com texto âmbar, 13px.

### Navigation
- Links em cinza-tinta sem sublinhado; hover em tinta; página atual com sublinhado de 2px em âmbar. O seletor de idioma é uma pílula com borda. Quebra de linha no celular.

### Recursos
- Ícone de traço de 26px em âmbar ao lado de título de 18px e descrição em cinza-tinta; em grade de duas colunas.

## Do's and Don'ts

### Do:
- **Do** manter o sol como único acento e usá-lo com parcimônia.
- **Do** usar cantos de 10 a 14px, bordas de 1px e a sombra difusa de cartão.
- **Do** ligar toda cor a uma variável e dar o par escuro de cada uma.
- **Do** manter o foco visível: contorno de 3px em âmbar.
- **Do** sinalizar conteúdo ausente com marcador tracejado em vez de inventá-lo.

### Don't:
- **Don't** adicionar fontes web, gradientes decorativos nem uma segunda cor de acento.
- **Don't** usar amarelo do sol como cor de texto ou de linha sobre papel claro.
- **Don't** usar sombra no tema escuro; use tom e borda.
- **Don't** fabricar capturas, números ou depoimentos.
- **Don't** passar de 920px de largura de conteúdo nem de 68ch em texto corrido.
