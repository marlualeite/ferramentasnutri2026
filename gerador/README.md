# Gerador dos questionários de pré-consulta

Cada questionário é descrito num arquivo `spec_*.py` (título, introdução e perguntas por seção). O `questionario.py` monta a página no design system, usando a Roda da Saúde como base de estilo, salvamento e envio do PDF.

```
python3 gerador/questionario.py gerador/spec_raio_x.py
```

Tipos de pergunta: `t` texto curto, `a` texto longo, `d` data, `r` uma opção, `m` várias opções, `e` escala de notas. O 4º item é 1 para obrigatória.
