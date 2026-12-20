# Exercícios de SQL

Cada exercício roda na base fictícia construída pelo dbt (DuckDB). Escreva sua resposta em
`exercicios/respostas/NN.sql` (por exemplo `01.sql`) e rode `python corrigir.py`.

As tabelas disponíveis: `fct_kyc_cases`, `dim_analysts`, `stg_kyc__cases`, `stg_kyc__events`, `stg_kyc__analysts` e as cruas
`raw_kyc_cases`, `raw_kyc_events`, `raw_analysts`. O corretor compara o **resultado**, não o texto:
qualquer consulta que devolva as mesmas linhas e colunas está certa.

## 01. Casos por mês

Conte quantos casos foram **criados** por mês em 2026. Colunas: `mes`, `casos`. Ordene por mês.

> Snowflake: Igual no Snowflake.

## 02. A pegadinha do BETWEEN

Conte os casos criados em **novembro de 2026 inteiro**, sem perder nenhum do dia 30. Coluna: `casos`.

> Snowflake: `BETWEEN '2026-11-01' AND '2026-11-30'` perde o dia 30 depois da meia-noite, aqui e no Snowflake.

## 03. Horas por caso

Para cada caso **fechado**, calcule as horas entre `created_at` e `closed_at`. Colunas: `case_id`, `horas`.

> Snowflake: No Snowflake: `DATEDIFF('minute', created_at, closed_at)`. A ordem é sempre (unidade, início, fim).

## 04. Último evento de cada caso

Traga o **último** evento de cada caso. Colunas: `case_id`, `event_type`, `event_at`.

> Snowflake: `QUALIFY` existe no DuckDB e no Snowflake.

## 05. Taxa de offboarding por país

Por país, calcule a taxa de casos fechados com decisão `OFFBOARD`, sem risco de divisão por zero. Colunas: `customer_country`, `taxa_offboard` (de 0 a 1).

> Snowflake: `COUNT_IF` e `NULLIF` funcionam igual no Snowflake.

## 06. Mediana contra média

Por nível de risco, traga a média, a mediana e o percentil 90 das horas dos casos fechados. Colunas: `risk_level`, `media`, `mediana`, `p90`.

> Snowflake: No Snowflake o P90 é `PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY handling_hours)`.

## 07. Teste de controle: HIGH sem EDD

Todo caso de risco `HIGH` fechado deveria ter um evento `EDD_REVIEW`. Liste as **exceções** usando `LEFT JOIN` com a tabela de eventos. Coluna: `case_id`.

> Snowflake: Esse padrão (quem deveria ter X e não tem) é a base de muito teste de controle.

## 08. Tempo entre eventos

Para cada evento, calcule quantos minutos se passaram desde o evento anterior **do mesmo caso**. Colunas: `event_id`, `minutos_desde_anterior` (vazio no primeiro evento).

> Snowflake: `LAG` funciona igual no Snowflake; troque `date_diff` por `DATEDIFF`.

## 09. Analistas com mais casos fechados

Por time e analista, conte os casos fechados e fique só com quem fechou **mais de 150**. Colunas: `team`, `analyst_name`, `fechados`.

> Snowflake: `WHERE` filtra linhas antes de agrupar; `HAVING` filtra os grupos.

## 10. Duplicatas na carga

Na tabela crua, encontre os `case_id` que aparecem mais de uma vez. Colunas: `case_id`, `vezes`.

> Snowflake: É por isso que o `stg_kyc__cases` existe: ele fica só com a carga mais nova de cada caso.

As respostas oficiais estão em [`gabarito/`](gabarito/). Tente antes de olhar.
