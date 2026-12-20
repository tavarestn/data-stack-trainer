# Treino de dados: SQL, Snowflake, dbt, Superset e Lightdash

![tests](https://github.com/tavarestn/data-stack-trainer/actions/workflows/ci.yml/badge.svg)
![dbt](https://img.shields.io/badge/dbt-duckdb-ff694b)
![idioma](https://img.shields.io/badge/idioma-português-009c3b)

**Um jeito prático de aprender a stack de dados moderna do zero: um quiz no estilo de app de idiomas,
uma base fictícia de casos de KYC, um projeto dbt de verdade e exercícios de SQL com correção automática.**

Montei este treino quando precisei aprender Snowflake, dbt, Superset e Lightdash rápido, vindo do
Databricks. Explicação simples, uma pergunta por vez, e depois mão na massa numa base que imita um
sistema real, com os defeitos que um sistema real tem.

![Quiz](docs/screenshot.png)

## O que tem aqui

| Parte | O que é |
|---|---|
| [**Quiz**](https://tavarestn.github.io/data-stack-trainer/) | 55 perguntas de múltipla escolha em 7 temas (Fundamentos, Snowflake, SQL, dbt, Superset, Lightdash e Compliance), com explicação de cada resposta, sequência de acertos e revisão dos erros. Um arquivo HTML, sem servidor |
| [**Base fictícia**](data/generate.py) | 2.000 casos de KYC, 6,6 mil eventos e 12 analistas, inventados. Com defeitos de propósito: duplicatas na carga, textos com maiúsculas misturadas, datas como texto, valores vazios |
| [**Projeto dbt**](dbt/) | Sources, staging (limpeza), marts (`fct_kyc_cases`, `dim_analysts`), 13 testes de dados e as métricas no formato do Lightdash. Roda no DuckDB, sem precisar de conta em nada |
| [**Exercícios de SQL**](exercicios/) | 10 exercícios, do `GROUP BY` ao teste de controle com `LEFT JOIN`, com nota sobre a diferença para o Snowflake e um corretor automático |
| [**Guia de BI**](superset/) | Como ligar Superset e Lightdash à base e exercícios de painel, alerta e camada de métricas |

## Como começar

**Só o quiz:** jogue direto em **[tavarestn.github.io/data-stack-trainer](https://tavarestn.github.io/data-stack-trainer/)**, no computador ou no celular. Seu progresso fica salvo no navegador.

**A prática completa:**

```bash
git clone https://github.com/tavarestn/data-stack-trainer.git
cd data-stack-trainer
pip install -r requirements.txt

cd dbt
dbt seed --profiles-dir .      # carrega o dado cru
dbt build --profiles-dir .     # constrói staging e marts e roda os testes
cd ..

# escreva sua resposta, por exemplo, em exercicios/respostas/01.sql
python corrigir.py             # ✅ ou ❌ com a explicação do que não bateu
```

O corretor compara o **resultado**, não o texto da consulta: qualquer SQL que devolva as mesmas
linhas e colunas do gabarito está certo.

## O que a base ensina sem você perceber

- **Granularidade:** `raw_kyc_cases` tem duplicatas da carga; `stg_kyc__cases` fica com a versão mais
  nova de cada caso. Contar na tabela errada dá número errado.
- **Cauda longa:** a mediana de horas por caso é 10,2 e a média é 15,4. Por isso a mediana é a métrica
  certa para tempo de atendimento.
- **Teste de controle:** 9 casos de risco alto foram fechados sem revisão de EDD. O exercício 07 pede
  para encontrar todos.

## Por que dbt no DuckDB

O DuckDB roda dentro do Python, sem servidor nem conta, e fala um SQL muito parecido com o do Snowflake
(`QUALIFY`, `COUNT_IF`, `DATE_TRUNC`). Cada exercício diz o que muda no Snowflake. Para levar o projeto
para um Snowflake de verdade, basta trocar o `profiles.yml`.

---
Feito por **Antonio Tavares**: KYC, crimes financeiros, dados e automação com IA. Dados 100% fictícios.
