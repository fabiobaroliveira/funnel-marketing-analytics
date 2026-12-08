# AutoNova: Diagnóstico de Queda de Eficiência no Funil de Marketing

Projeto de portfólio: análise de dados aplicada a um funil de marketing automotivo,
simulando o cenário de uma montadora fictícia ("AutoNova") na Grande São Paulo.

## Problema de Negócio

A partir de maio de 2025, o investimento em mídia paga aumentou, mas a eficiência do
funil (CTR, conversão de lead, custo por lead) piorou de forma simultânea em todos os
canais. Este projeto investiga a causa e traz recomendações acionáveis.

Veja o relatório completo, com achados e recomendações, em `docs/pagina_google_sites_autonova_v2.md`
(também publicado no [portfólio](https://sites.google.com/view/fbarbosaoliveira/início)).

## Estrutura do repositório

```
funnel-marketing-analytics/
├── dados/              → dataset gerado (parquet e csv)
├── notebooks/          → EDA em Jupyter
├── scripts/            → script de geração de dados (gerar_dados_funil.py)
└── docs/                → problema de negócio, relatório final, gráficos
```

## Stack

Python (pandas, numpy, matplotlib, seaborn), Jupyter.

## Principais achados

- Investimento em mídia subiu ~35% em maio/2025, mas o custo por lead quase dobrou
  (R$ 26 → R$ 48).
- A queda de eficiência foi um degrau abrupto no dia 1º de maio, simultâneo em todos
  os canais (pagos e orgânico). Isso aponta para uma causa externa comum.
- Display foi o canal mais impactado, com CPL chegando a R$ 184.

## Gráficos

**O investimento subiu em maio e o custo por lead deu um salto**

![Investimento em mídia e custo por lead por mês](docs/graficos/investimento_e_cpl.png)

**Display é o canal com maior custo por lead** (CRM/Email aparece zerado por não ter custo de mídia)

![Custo por lead por canal](docs/graficos/cpl_por_canal.png)

**A queda de CTR acontece em 1º de maio, em todos os canais**

![CTR diário por canal](docs/graficos/ctr_diario_por_canal.png)

Relatório completo e recomendações em `docs/`.

---
*Dados sintéticos, gerados para fins de portfólio. Não representam uma empresa real.*
