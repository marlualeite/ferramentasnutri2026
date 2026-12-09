# Ferramentas Nutricionais · Lua Leite

Ferramentas de coaching nutricional e comportamento alimentar de **Lua Leite**, nutricionista (CRN/DF 16507 · @lualeitenutri).

Cada ferramenta é uma página interativa: a paciente preenche na tela, as respostas ficam salvas só no navegador dela (nada vai para servidor) e ela pode imprimir ou salvar em PDF.

## Ferramentas

**Questionários de pré-consulta**
- [Raio-X Saúde da Mulher](raio-x-saude-da-mulher/)
- [Mapa da Longevidade](mapa-da-longevidade/)
- [Check-up Canetas Emagrecedoras](check-up-canetas-glp1/)

**Autoavaliação**
- [Roda da Saúde](roda-da-saude/)
- [Checklist da Nutrição Gentil](checklist-da-nutricao-gentil/)
- [Teste BENA de Perfil Alimentar](teste-bena-de-perfil-alimentar/)
- [Teste DISC](teste-disc/)
- [Vitalidade](vitalidade/)

**Coaching nutricional**
- [A Grande Jornada](a-grande-jornada/)
- [Meta SMART](meta-smart/)
- [Questionário Missão Saúde](questionario-missao-saude/)
- [Posicionamento de Vida](posicionamento-de-vida/)
- [Avaliação de Mudanças](avaliacao-de-mudancas/)
- [Planejamento e Gestão de Mudanças](planejamento-e-gestao-de-mudancas/)
- [Aniquilando os Bloqueadores Mentais](aniquilando-os-bloqueadores-mentais/)
- [Ativação Comportamental](ativacao-comportamental/)

**Comportamento alimentar**
- [Diário Alimentar](diario-alimentar/)
- [Construção do meu Comportamento Alimentar](construcao-do-meu-comportamento-alimentar/)
- [Ressignificação em 6 Passos](ressignificacao-em-6-passos/)
- [Trabalhando Crenças Limitantes](trabalhando-crencas-limitantes/)
- [Contornando Vícios](contornando-vicios/)

**Guias para pacientes**
- [Manual dos FODMAPs](manual-dos-fodmaps/)
- [Manual da Creatina](manual-da-creatina/)

## Design system

- [Design system da marca](design-system/) (página web) · [baixar em PDF](design-system/Design-System-Lua-Leite-Nutricionista.pdf)

## Como está organizado

- `index.html`: página inicial com todas as ferramentas.
- Uma pasta por ferramenta, cada uma com o seu `index.html`. As páginas não dependem de nenhum outro arquivo (a logo vai embutida), então dá para abrir, copiar ou enviar cada uma sozinha.
- `assets/`: a logo em PNG, nas versões principal e clara.
- Visual: design system Marlua (Cormorant Garamond, DM Sans e DM Mono; terra, sage e creme).

## Envio do PDF para o Drive

O script em `apps-script/Code.gs` salva cada PDF em **Consultório Lua Leite Nutri › Pacientes › nome da paciente**. Depois de mudar o script, publique uma nova versão da mesma implantação (Implantar → Gerenciar implantações → editar → Nova versão) para o link continuar o mesmo.

## Publicar como site (GitHub Pages)

Settings → Pages → Source: *Deploy from a branch* → Branch: `main`, pasta `/ (root)` → Save. O endereço fica `https://marlualeite.github.io/ferramentasnutri2026/`.
