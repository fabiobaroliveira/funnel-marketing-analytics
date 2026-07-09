# AutoNova: Diagnóstico de Queda de Eficiência no Funil de Marketing

*Projeto de portfólio, dados sintéticos. Cenário: montadora fictícia, Grande São Paulo, jan-jun/2025*

---

## Sumário Executivo

A partir de maio de 2025, a AutoNova aumentou o investimento em mídia paga em cerca de 35%,
mas o custo por lead quase dobrou, saindo de R$ 26 para R$ 48. A queda de eficiência foi
simultânea em todos os canais, pagos e orgânico, no mesmo dia. Isso descarta um problema
isolado de plataforma e aponta para uma causa externa comum. A análise identifica onde a
queda ocorre, qual canal é o mais crítico, e traz recomendações objetivas para o time de
marketing agir.

---

## O Problema de Negócio

A AutoNova, montadora fictícia atuando na Grande São Paulo, aumentou o investimento em mídia
paga a partir de maio de 2025, mas passou a observar uma queda simultânea nas taxas de
conversão em todos os canais de aquisição: Meta Ads, Google Ads, CRM/Email e Display. O time
de marketing não sabia se a causa era um problema pontual de um canal específico ou algo mais
amplo, e sem essa resposta não havia como decidir onde agir.

**Objetivo:** analisar o funil de marketing (Impressões, Cliques, Sessões, Leads, Test Drives
e Vendas) para identificar em qual etapa e em quais canais a eficiência caiu, e determinar se
a causa é isolada por canal ou estrutural e comum a todos.

---

## Achados

### 1. Investimento em alta, retorno em queda

*[Inserir aqui: gráfico "Investimento em Mídia por Mês" + "Custo por Lead ao longo do tempo"]*

O budget de mídia saltou de cerca de R$ 73-76 mil por mês (jan-abr) para R$ 99-102 mil por mês
(mai-jun), um aumento de aproximadamente 35%. No mesmo período, o custo por lead (CPL) quase
dobrou, de R$ 26 para R$ 48. A correlação entre impressões e leads é negativa (-0,40): mais
mídia gerando, literalmente, menos resultado.

### 2. A queda é um degrau abrupto, não gradual

*[Inserir aqui: gráfico "CTR diário por canal, visão granular"]*

O CTR caiu de forma súbita no dia 1º de maio, ao mesmo tempo em todos os 4 canais, inclusive
no CRM/Email, que é orgânico e não tem custo de mídia. Esse padrão descarta uma causa isolada
de canal, como mudança de algoritmo de uma plataforma específica, e aponta para uma causa
externa comum, provavelmente ligada ao criativo, à mensagem da campanha ou à proposta de valor
percebida pelo público nesse período.

### 3. Display é o canal mais ineficiente

*[Inserir aqui: gráfico "Custo por Lead (CPL) por Canal ao longo do tempo"]*

Display já era o canal de CPL mais alto antes da queda (R$ 90-95) e foi o que mais piorou
depois (R$ 185), quase dobrando de novo. Meta Ads e Google Ads também dobraram de custo
(de cerca de R$ 29 para R$ 53), mas de forma mais moderada. CRM/Email seguiu com custo zero,
como esperado por ser um canal de relacionamento, não de mídia paga.

### 4. Dado limpo, achado confiável

A base não apresenta nulls, duplicatas ou outliers em CTR. A queda encontrada não é ruído de
qualidade de dados. É um sinal real e consistente no funil.

---

## Recomendações Acionáveis

| Recomendação | Justificativa | Ação Proposta |
|---|---|---|
| **Investigar mudança de criativo/mensagem em torno de 1º/maio** | Queda simultânea em todos os canais, incluindo orgânico, descarta causa isolada de plataforma. | Revisar histórico de campanhas lançadas nesse período. Comparar criativo e oferta de abril com os de maio. |
| **Pausar ou revisar Display prioritariamente** | CPL de Display é o mais alto da base e o que mais degradou (quase 2x). | Reduzir alocação de budget em Display até nova campanha ser testada. Realocar para Meta e Google. |
| **Testar hipótese de saturação de audiência** | Campanha rodando sem mudança desde janeiro pode estar com fadiga de público. | Rodar teste A/B com criativo novo em fração do budget antes de reverter a estratégia inteira. |
| **Monitorar CPL semanalmente por canal** | A queda foi um degrau abrupto. Sem monitoramento frequente, levou meses para ser identificada. | Implementar alerta automático (ver v2 do projeto) para detectar quedas parecidas mais cedo. |

---

## Limitações

- Dados sintéticos gerados para fins de portfólio. Os padrões e a magnitude das quedas não
  representam uma empresa real.
- Período de 6 meses (jan-jun/2025), insuficiente para confirmar sazonalidade estrutural,
  apenas o padrão pontual observado.

## Próximos Passos (v2 do projeto)

- Enriquecer o dataset com funil completo (de Impressions a Orders) e métricas de mídia
  detalhadas (CPM, CPC).
- Construir alerta semanal automatizado (Python para Excel) para detectar quedas como essa
  antes que se estendam por dois meses.
- Publicar dashboard Power BI com 3 camadas: funil completo, breakdown por canal e qualidade
  de dados.

---

**📂 Notebook técnico completo:** [link para o GitHub]
