# Daily Solutions (site)

Site estático em português (raiz) e inglês (`/en/`), publicado com GitHub Pages.

- Os textos e o layout ficam em `build.py`; o estilo em `styles.css`.
- Depois de editar, gere as páginas: `python3 build.py` (só usa a biblioteca padrão do Python).
- O HTML gerado é versionado: o Pages apenas serve os arquivos.
- Quando o ChefLab estiver na Google Play, preencha `STORE` em `build.py` para trocar "Em breve" pelo botão da loja.
- Jogo: o nome está em `GAME` no `build.py`; quando estiver na Google Play, preencha `GAME_STORE`.
- Domínio próprio: `https://dailysolutions.dev.br/` (arquivo `CNAME` na raiz e `BASE` em `build.py`). O endereço antigo do github.io redireciona para ele.
