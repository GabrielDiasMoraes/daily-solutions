# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- Desenvolvedores Unity que avaliam e aprendem a usar Daily Notifications e Daily Asset Finder (vindos da Unity Asset Store ou de busca).
- Cozinheiros caseiros que conhecem o ChefLab e querem ver os recursos e baixar na Google Play.
- Revisores de loja (Google Play, Asset Store), que precisam achar as páginas de privacidade e contato.
- Contratantes, que leem o site como portfólio de Gabriel Dias Moraes como desenvolvedor.

## Product Purpose

Site da marca Daily Solutions: apresenta o app ChefLab (caderno de receitas com timers, Android e Wear OS) e as ferramentas Unity Daily Notifications e Daily Asset Finder, com instruções de uso, políticas de privacidade por app e da conta, e contato. Sucesso: cada público acha o que veio buscar (baixar, aprender a usar, validar a privacidade, avaliar o autor) em poucos toques.

## Positioning

Desenvolvedor solo, pé no chão: um dev de Unity que faz as próprias ferramentas e apps para o dia a dia, sem anúncios nem rastreamento. Quem escreve é uma pessoa, não uma empresa.

## Operating Context

Site estático em português (raiz) e inglês (`/en/`), publicado no GitHub Pages. Textos e layout ficam em `build.py` (só biblioteca padrão do Python), estilo em `styles.css`; o HTML gerado é versionado. Páginas: início, ChefLab, Daily Notifications, Daily Asset Finder, política de privacidade global e por app.

## Capabilities and Constraints

- Manter site estático gerado por `build.py`, sem framework nem dependências.
- PT e EN em paridade: toda mudança vale para as duas línguas.
- ChefLab ainda "Em breve" na Google Play; `STORE` em `build.py` troca isso pelo botão da loja.
- O conteúdo das políticas de privacidade não deve ser alterado sem pedido explícito.

## Brand Commitments

Nome Daily Solutions; autor Gabriel Dias Moraes; favicon em `favicon.svg`. Tom direto, em primeira pessoa quando fala do autor.

## Evidence on Hand

Não existem capturas de tela do ChefLab nem logo próprio ainda (há apenas marcadores "Captura de tela em breve"). Não inventar depoimentos, números de downloads, avaliações nem preços.

## Product Principles

1. Utilidade antes de enfeite: cada página responde a uma tarefa concreta do visitante.
2. Uma pessoa por trás: transparência sobre quem faz e por quê.
3. Privacidade é fato verificável, não slogan: políticas claras e fáceis de achar.
4. Nada fabricado: sem provas, capturas ou métricas que não existam.
5. PT e EN com o mesmo peso.
