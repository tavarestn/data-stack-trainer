# Treino de BI: Superset e Lightdash

Depois de rodar o dbt, a base `dbt/treino.duckdb` tem as tabelas prontas. Este guia mostra como
ligar as duas ferramentas de BI a ela e propõe exercícios de painel.

> Os passos de instalação abaixo seguem a documentação oficial de cada ferramenta e podem mudar entre
> versões. Os exercícios de SQL e o projeto dbt deste repositório são testados automaticamente; esta
> parte de BI, não.

## Superset

1. Instale o Superset seguindo a documentação oficial (a forma mais simples é com Docker).
2. Instale o conector do DuckDB no mesmo ambiente: `pip install duckdb-engine`.
3. Em **Settings → Database Connections → + Database**, escolha *Other* e use a URI
   `duckdb:////caminho/completo/para/dbt/treino.duckdb`.
4. Em **Datasets**, crie um dataset físico para `main_marts.fct_kyc_cases`.

### Exercícios no Superset

1. **SQL Lab:** rode o exercício 06 (média, mediana e P90 por risco) e transforme o resultado em gráfico de barras.
2. **Métrica no dataset:** crie a métrica `taxa_offboard` = `COUNT_IF(decision = 'OFFBOARD') * 1.0 / NULLIF(COUNT_IF(is_closed), 0)`.
3. **Gráfico de linha:** casos criados por semana, com *time grain* semanal.
4. **Dashboard:** junte os gráficos, adicione um *native filter* por `risk_level` e ative o *cross-filtering*.
5. **Alerta:** configure um *Alert* que dispara quando houver mais de 5 casos `HIGH` fechados sem `EDD_REVIEW`
   (a consulta do exercício 07, envolvida num `COUNT(*)`).
6. Em qualquer gráfico, abra **View query** e compare o SQL gerado com o que você escreveria.

## Lightdash

O Lightdash lê as métricas do próprio projeto dbt. As deste repositório estão em
[`dbt/models/marts/_marts.yml`](../dbt/models/marts/_marts.yml), no bloco `meta`:
*Total de casos*, *Casos fechados*, *Mediana de horas por caso*, *P90 de horas por caso* e
*Taxa de offboarding*.

O Lightdash precisa de um banco que ele suporte (Postgres, Snowflake, BigQuery e outros). O DuckDB não
está na lista, então, para usar o Lightdash, rode o mesmo projeto dbt num Postgres local:

1. Suba um Postgres (por exemplo, com Docker) e instale `dbt-postgres`.
2. Adicione um target `postgres` ao [`dbt/profiles.yml`](../dbt/profiles.yml) e rode
   `dbt seed --target postgres && dbt build --target postgres`.
3. Instale a CLI do Lightdash, faça login na sua instância e rode `lightdash deploy --create` dentro da pasta `dbt/`.

### Exercícios no Lightdash

1. No **Explore** de `fct_kyc_cases`, monte *Total de casos* (métrica, laranja) por `customer_country` (dimensão, azul).
2. Adicione `created_at` por mês e um filtro `risk_level = HIGH`.
3. Crie uma **table calculation** com o percentual do total de cada país.
4. Renomeie uma coluna no dbt, faça o deploy de novo e veja o que aparece na tela de **Validation**.
5. Compare: a *Taxa de offboarding* do Lightdash bate com a métrica que você criou no Superset? Se não bater,
   descubra qual das duas definições está diferente. Esse é o motivo de existir uma camada de métricas.
