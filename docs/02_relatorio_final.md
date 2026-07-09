# Relatório Final: Conclusões e Recomendações

## Conclusões

A análise do funil de marketing revelou, com clareza, a causa e o padrão da queda de
eficiência observada na **AutoNova** a partir de maio de 2025. Os dados mostram que o
problema não está concentrado em um único canal — é uma **queda simultânea e abrupta**,
que aparece no mesmo dia (1º de maio) em Meta Ads, Google Ads, Display e até no CRM/Email
(canal orgânico, sem custo de mídia).

Os achados mais relevantes, em ordem de impacto:

1. **Investimento em alta, retorno em queda:** o budget de mídia subiu ~35% em maio, mas o
   custo por lead (CPL) quase dobrou, de R$ 26 para R$ 48. A correlação entre impressões e
   leads é **negativa** (-0,40) — mais mídia, literalmente, gerando menos resultado.
2. **Degrau abrupto, não gradual:** o CTR caiu de forma súbita no dia 1º/maio em todos os
   canais ao mesmo tempo, incluindo o CRM/Email (orgânico). Isso descarta uma causa isolada
   de canal (ex: mudança de algoritmo de uma plataforma específica) e aponta para uma
   **causa externa comum** — provavelmente ligada ao criativo, à mensagem da campanha ou à
   proposta de valor percebida pelo público.
3. **Display é o canal mais ineficiente:** já era o canal de CPL mais alto antes da queda
   (R$ 90-95) e foi o que mais piorou depois (R$ 185) — quase dobrando de novo.
4. **Dado limpo, achado confiável:** zero nulls, zero duplicatas, zero outliers em CTR — a
   queda encontrada não é ruído de qualidade de dados, é um sinal real no funil.

## Recomendações Acionáveis

| Recomendação | Justificativa (Baseada nos Dados) | Ação Proposta |
|---|---|---|
| **1. Investigar mudança de criativo/mensagem em torno de 1º/maio** | Queda simultânea em todos os canais, incluindo orgânico, descarta causa isolada de plataforma. | Revisar o histórico de campanhas e comunicações lançadas nesse período; comparar criativo/oferta de abril vs. maio. |
| **2. Pausar ou revisar Display prioritariamente** | CPL de Display é o mais alto da base e o que mais degradou (quase 2x). | Reduzir alocação de budget em Display até nova campanha ser testada; realocar para Meta/Google, que degradaram menos. |
| **3. Testar hipótese de saturação de audiência** | Campanha rodando sem mudança desde janeiro pode estar com fadiga de público. | Rodar teste A/B com criativo novo em uma fração do budget antes de reverter a estratégia inteira. |
| **4. Monitorar CPL semanalmente por canal** | A queda foi um degrau abrupto — sem monitoramento frequente, o problema levou meses para ser identificado. | Implementar alerta automático (ver v2 do projeto: Weekly Funnel Alert) para detectar quedas similares mais cedo. |

## Limitações

* Dados sintéticos gerados para fins de portfólio — os padrões e a magnitude das quedas
  não representam uma empresa real.
* Período de 6 meses (jan-jun/2025) — não é suficiente para confirmar sazonalidade
  estrutural, apenas o padrão pontual observado.

## Próximos Passos

* Enriquecer o dataset com funil completo (Impressions→Orders) e métricas de mídia
  detalhadas (CPM, CPC) — ver **v2** do projeto.
* Construir alerta semanal automatizado (Python → Excel) para detectar quedas como essa
  antes que se estendam por dois meses.
* Publicar dashboard Power BI com as 3 camadas: funil, canal e qualidade de dados.
