# PLANO DE NEGÓCIO — KODEX AGENCY
> Sites para pequenos negócios americanos | Versão 1.0 | 2026

---

## 1. RESUMO DA ESTRATÉGIA

Oferecer sites profissionais para pequenos negócios nos EUA (nail salons, restaurantes, clínicas) que não têm site ou têm sites ruins. A abordagem é criar um **site preview gratuito por 7 dias** e enviar para o lead como estratégia de conversão.

---

## 2. IDENTIDADE DA AGÊNCIA

| Item | Definição |
|---|---|
| Nome da agência | Kodex Agency |
| Domínio | kodexagency.com (verificar disponibilidade no Namecheap) |
| Email profissional | hello@kodexagency.com (criar no Zoho Mail — gratuito) |
| Posicionamento | Agência de web design para pequenos negócios nos EUA |
| Logo | Símbolo: colchetes `< >` com barra `/` no meio. Cores: azul e preto. Gerar SVG no Claude Code |

**A fazer no Claude Code:** Logo SVG final + site de portfólio da agência + página de serviços

---

## 3. STACK DE FERRAMENTAS

| Função | Ferramenta | Custo |
|---|---|---|
| Criar sites | Claude Code (terminal) | Incluso no plano Pro |
| Hospedagem preview | Vercel | Gratuito |
| Busca de leads | Script Google Maps API | Gratuito (crédito $200/mês) |
| Cobrar clientes | Stripe | ~2,9% + $0,30 por venda |
| Receber em dólar | Wise | ~1% de conversão |

---

## 4. NICHO E REGIÃO ALVO

**Nicho escolhido: Nail Salons / Salões de Beleza**
- Muitos estabelecimentos sem site ou com site desatualizado
- Donos frequentemente imigrantes (brasileiros, vietnamitas) — receptivos a melhorias
- Sites simples: galeria, serviços, preços, agendamento
- Alta densidade nas cidades da Florida

**Região: Florida (EUA)**
- Orlando, Miami, Tampa — alta concentração de nail salons
- Muitos donos brasileiros — facilita comunicação
- Mercado acostumado a pagar bem por serviços digitais

---

## 5. TABELA DE PREÇOS (em dólar)

| Serviço | Valor USD | Observação |
|---|---|---|
| Landing Page (1–3 páginas) | $299 | Preço de entrada para primeiros clientes |
| Site Completo (4–6 páginas) | $800 – $1.500 | Com blog ou CMS |
| Hospedagem mensal | $30 – $80/mês | Renda passiva recorrente |
| Manutenção mensal | $80 – $200/mês | Atualizações e suporte |
| E-commerce simples | $2.000 – $4.000 | Apenas se solicitado |

---

## 6. FLUXO DE TRABALHO SEMANAL

**Segunda — Prospecção**
- Rodar script Google Maps API para buscar leads
- Filtrar negócios sem site ou com site ruim
- Preencher planilha: Nome, Email, Telefone, Problema, Prioridade
- Separar os 10 melhores para pesquisa aprofundada

**Terça e Quarta — Criação dos Sites Preview**
- Pesquisar reviews, cores e concorrentes do lead (10 min por lead)
- Gerar site com Claude Code usando super prompt
- Fazer deploy na Vercel (URL: `nomedocliente.vercel.app`)
- Testar no celular + checklist de qualidade

**Quinta e Sexta — Envio de Emails**
- Enviar 5–10 emails de primeiro contato
- Follow-up 1 nos leads da semana passada (3–4 dias)
- Follow-up 2 nos leads de 2 semanas atrás (7 dias)
- Responder interessados em até 4 horas

---

## 7. COMO RECEBER PAGAMENTO

**Setup recomendado: Stripe + Wise**

| Ferramenta | Função | Taxa |
|---|---|---|
| Stripe | Cobrar cliente por cartão (link de pagamento) | ~2,9% + $0,30 |
| Wise | Receber dólar e converter para real | ~1% |
| PayPal | Alternativa mais conhecida (taxa maior) | ~3,5% + $0,30 |
| Zelle | Transferência direta sem taxa | Gratuito |

**Fluxo do dinheiro:**
Cliente paga por cartão → Stripe → Wise (conta USD) → Converte para Real → Conta brasileira

---

## 8. CHECKLIST DE CONFIGURAÇÃO INICIAL

- [ ] Assinar Claude Pro (claude.ai/upgrade)
- [ ] Instalar Node.js no computador
- [ ] Instalar Claude Code: `npm install -g @anthropic-ai/claude-code`
- [ ] Criar conta no Google Cloud Console
- [ ] Ativar Places API e gerar chave
- [ ] Criar conta na Vercel (vercel.com)
- [ ] Criar conta na Wise (wise.com)
- [ ] Criar conta no Stripe (stripe.com)

---

## 9. SUPER PROMPT PARA CRIAR SITES (Claude Code)

Cole no Claude Code substituindo os campos entre colchetes:

```
Create a modern, professional landing page for a [TIPO] called [NOME] located in [CIDADE, ESTADO].

Services offered: [SERVIÇO 1], [SERVIÇO 2], [SERVIÇO 3]
Design: Clean, modern, trustworthy. [COR PRIMÁRIA] and [COR SECUNDÁRIA] palette with white backgrounds.

Sections:
1) Hero with headline + CTA "[AÇÃO]"
2) Services with icons
3) About
4) Testimonials (3 based on: [REVIEWS REAIS])
5) Contact with address, phone, Google Maps
6) Footer with social links

Technical: Responsive mobile-first, fast loading, smooth scroll, contact form to [EMAIL], SEO meta tags for "[KEYWORDS]"
```

---

## 10. TEMPLATES DE EMAIL (cold outreach)

### Email 1 — Para negócio SEM site
**Subject:** `I built a website for [Business Name] — take a look`

```
Hi [Name],

Found [Business Name] on Google Maps — [X] great reviews! A website would help more people find you. I created one:

[LINK DA DEMO]

Mobile-friendly, your services + location + booking button. Ready in 5 days for $[PREÇO]. Preview up for 7 days.

Best,
[Seu Nome] | Web Developer
```

### Email 2 — Para negócio com site RUIM
**Subject:** `Modern website concept for [Business Name]`

```
Hi [Name],

I came across [Business Name] while looking for [niche] in [City] and noticed your online presence could use a modern refresh to better match the quality of your services.

I created a concept for you — here's a live preview:

[LINK DA DEMO]

Includes responsive mobile design, booking/contact form, and optimized layout. Final version in 5 business days for $[PREÇO]. Preview available 7 days.

Best,
[Seu Nome] | Web Developer
```

### Follow-up 1 (3–4 dias depois)
**Subject:** `Re: Website concept for [Business Name]`

```
Hi [Name], just following up. Preview still active: [LINK]. Would you have 5 min to look? Happy to answer questions.

Best, [Nome]
```

### Follow-up 2 (7 dias depois)
**Subject:** `Re: Website — last chance to preview`

```
Hi [Name], taking the preview down soon. Here's the link one more time: [LINK]. No pressure!

Best, [Nome]
```

---

## 11. MODELO DE INVOICE

| Campo | Conteúdo |
|---|---|
| INVOICE # | 001 |
| Date | [DATA] \| Due: Upon receipt |
| From | [SEU NOME] \| [SEU EMAIL] |
| To | [NOME DO CLIENTE] \| [BUSINESS NAME] |
| Serviço | Responsive landing page (mobile + desktop) + Contact form + SEO + Domain setup + Hosting (1yr) + 30 days post-launch support |
| Total | $[PREÇO] |
| Payment terms | 50% upfront \| 50% on delivery |
| Pay via | Stripe (cartão) / Wise / PayPal |
