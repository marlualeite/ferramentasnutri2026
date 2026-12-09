# Lâminas de consulta

Página: https://marlualeite.github.io/ferramentasnutri2026/laminas/

Material de referência para os atendimentos (uso interno, a página não aparece no Google).

## Como adicionar lâminas

1. Coloque os arquivos (PDF, PNG, JPG ou WEBP) em `arquivos/`, uma subpasta por tema. Ex.: `arquivos/gestacao/suplementacao-na-gestacao.pdf`.
2. Rode `python3 laminas/gerar-lista.py` na raiz do repositório. Ele atualiza `laminas.json`.
3. Se quiser, ajuste em `laminas.json` o título, o tema ou a descrição de cada lâmina (o gerador mantém o que for escrito à mão).
