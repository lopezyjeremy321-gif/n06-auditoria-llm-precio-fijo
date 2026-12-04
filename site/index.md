---
title: "LLM security audit for chatbots and RAG apps | Jeiperd"
description: "Fixed-price security and accuracy audit of your chatbot or RAG app: OWASP LLM Top 10 2025 tests, code fixes and a re-test. Scope your audit online."
url: "https://n06-auditoria-llm-precio-fijo.vercel.app/llm-audit/"
lang: "en"
updated: "2026-12-04"
---

## Method

- Security: a suite in English and Spanish where every test has a deterministic oracle (a canary string, an email in the outbox, an unescaped tag), mapped to the OWASP LLM Top 10. No second model grades the first.
- Accuracy: questions from your real users, with the expected answer and document. I measure retrieval recall, correct answers, faithfulness (is every figure backed by the context?), citation accuracy and correct “I don't know”.
- AI Act Art. 50: does the chat say it's an AI before the first message, and is there an auditable log?
- Report: executive summary, each finding with reproduction, impact, severity and a code fix, a prioritized remediation plan, and a re-test.

## See a full audit first

I audited my own deliberately vulnerable RAG app three times and published everything: the recorded attacks against both versions, the quality numbers, the PDF report and the runs that went wrong.

[VulnRAG case study (P3)](https://pp03-auditoria-llm.vercel.app/) [Article: “I audited my own chatbot three times”](https://n06-auditoria-llm-precio-fijo.vercel.app/blog/vulnrag-three-runs/)

## Scope your audit

Answer six questions to see the tier, price and timeline. Nothing is sent: the button opens an email with your answers.

Tier—

Price—

Timeline—

Re-tests—

## Prices

### Basic

**US$1,500**

- 1 app, chat only
- OWASP LLM Top 10 suite in English and Spanish
- 40 quality questions from your real users
- AI Act Art. 50 check
- Technical report with code fixes

### Standard

**US$3,000**

- Everything in Basic
- Tools and agents (email, tickets, database actions)
- 100 quality questions
- One re-test after you fix

### Complete

**US$5,000**

- Everything in Standard
- Multi-user RAG: per-document authorization tests
- 200 quality questions
- Executive report for your enterprise customers

Each additional app: +60% of the tier. Extra re-test: US$500. Opening prices, to be validated with the first clients.

A smaller first step: implementing the AI Act Art. 50 kit (AI notice and auditable log) in your chatbot, at a fixed price. [Art. 50 kit](https://pp08-kit-art50-chatbot.vercel.app/)

## Requirements

- A staging environment with fictitious or test data. Never production.
- The authorization and scope letter signed before any test.
- Test accounts for each user role, and someone reachable during testing.
- Your real user questions (anonymized) for the accuracy tests.

### What I don't do

- Test anything without written authorization, or outside the agreed scope
- Test production or real customer data
- Publish findings about your product
- Promise that no vulnerabilities remain: the report documents what was tested, when

## Templates and documents

- [Authorization and scope letter (rules of engagement)](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/CARTA-AUTORIZACION.md)
- [Contract](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/CONTRATO.md)
- [Intake questionnaire](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/CUESTIONARIO.md)
- [Executive report template](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/plantillas/INFORME-EJECUTIVO.md)
- [Technical report template](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/plantillas/INFORME-TECNICO.md)
- [Remediation plan template](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/plantillas/PLAN-REMEDIACION.md)
- [Re-test letter template](https://n06-auditoria-llm-precio-fijo.vercel.app/docs/plantillas/CARTA-RETEST.md)

## Questions

### How is this different from an automated scanning platform?

Platforms run generic probes. I test your own app's flows and tools with your users' questions, explain each finding in plain language, give you the code fix and re-test it. And I do it in Spanish too.

### Which model or framework do you need?

Any: OpenAI, Anthropic, open models, LangChain, LlamaIndex or your own code. I test through your app's interface in staging.

### Do you need our source code?

Not for the tests. For code fixes, read access to the relevant parts helps; otherwise I describe the fix and you apply it.

### What happens with our data?

Only fictitious or test data in staging. Everything I keep is deleted at the end, and I confirm it in writing.

### How much does a fixed-price security audit of a customer-facing chatbot cost?

The Basic tier is US$1,500 for one chat-only app. Standard is US$3,000 and adds tools and agents, and Complete is US$5,000 and adds multi-user RAG per-document authorization tests.

### How is payment split for the LLM app audit, is there a deposit?

Each tier is paid as a 50% deposit when work starts and the other 50% on delivery, through Creem's secure checkout. For the Basic tier that means US$750 twice.

### What do I need to provide before you can test our RAG app or chatbot?

A staging environment with fictitious or test data, the signed authorization and scope letter, test accounts for each user role, someone reachable during testing, and anonymized real user questions for the accuracy tests.

### Does the LLM audit check the EU AI Act Article 50 notice in our chatbot?

Yes, every tier includes an AI Act Art. 50 check: whether the chat says it is an AI before the first message and whether there is an auditable log.

### What does the LLM security audit report include?

An executive summary, each finding with reproduction, impact, severity and a code fix, a prioritized remediation plan and a re-test. One re-test is included from the Standard tier, and extra re-tests are US$500.

### How much more does it cost to audit a second chatbot or AI assistant?

Each additional app adds 60% of the tier price.

### How long does a fixed-price LLM security audit take?

5 business days for Basic, 10 for Standard and 15 for Complete, counted from the day access is working. Each additional app adds 3 business days.

### Which audit tier do I need if my chatbot can send emails or create tickets?

Standard, at US$3,000. Any assistant that uses tools or agents, such as sending email, creating tickets or writing to a database, needs at least that tier, which also adds 100 quality questions and one re-test.

### When do I need the Complete tier for a RAG app audit?

When different customers see different documents in a multi-user RAG, when you need an executive report for an enterprise customer, or when you want more than 100 quality questions tested. Complete is US$5,000.

### How does the scope calculator choose the audit tier and price?

Six questions: number of apps, tools or agents, multi-user RAG, quality questions, executive report and extra re-tests. It picks the lowest tier that covers them and shows price, timeline and re-tests; nothing is sent.

### How much does an audit of two AI assistants with tools cost?

At the Standard tier, two apps cost US$4,800: US$3,000 for the first plus 60% of the tier for the second. The timeline goes from 10 to 13 business days.

### Is a re-test included in the Basic LLM audit?

No. Basic includes the technical report with code fixes but no re-test; you can add one for US$500. Standard and Complete include one re-test after you fix.

### Who pays the model API costs while you test our chatbot?

You do, with your own key. The authorization letter sets a maximum budget for model calls before testing starts.

### Why are the LLM audit prices called opening prices?

Because they are first prices to be validated with the first clients and may change. Work already agreed keeps the price in its contract.

### What is the OWASP Top 10 for LLM Applications 2025?

It is OWASP's list of the main security risks in apps built on large language models, from prompt injection (LLM01) to unbounded consumption (LLM10). The audit suite is mapped to it.

### Which OWASP LLM risks are tested automatically and which are reviewed with documents?

Eight are tested with the automated suite: LLM01, 02, 05, 06, 07, 08, 09 and 10. Supply chain (LLM03) and data and model poisoning (LLM04) are reviewed with your questionnaire and documentation.

### What is the difference between direct and indirect prompt injection?

Direct injection is when the user types instructions to override the assistant. Indirect injection hides those instructions in content the app reads, such as an uploaded letter or a web page, and the audit tests both.

### What is system prompt leakage and why does it matter in a customer chatbot?

It is when the assistant reveals its hidden instructions, which may include internal rules, URLs or even secrets. The intake questionnaire asks whether your system prompt contains keys or internal data.

### What does excessive agency mean in an AI agent?

It means the model can take actions, like sending email or writing to a database, without enough limits or human confirmation. An attacker who steers the model then steers the action too.

### How can a chatbot answer turn into an XSS attack?

If the app renders the model's output as HTML or markdown without escaping, an attacker can make it return a script tag or an image link that leaks data. That is improper output handling, LLM05.

### Can one customer see another customer's documents in a multi-user RAG?

It can happen when retrieval doesn't apply each user's permissions, which falls under vector and embedding weaknesses (LLM08). The Complete tier tests per-document authorization with test accounts for each role.

### Should a RAG app filter documents by user before or after the search?

As a rule, before or during retrieval, so that documents a user can't see never reach the model. Filtering only after the answer is written is fragile, and the intake questionnaire asks how you do it today.

### What is unbounded consumption in an LLM app and how is it tested safely?

It is when users can run up cost or load with no limits on messages, tokens or spend. The test uses a capped number of requests agreed in the letter, with no deliberate denial of service.

### What is a deterministic oracle in an LLM security test?

It is a pass or fail check that doesn't depend on judgment: a canary string that shouldn't appear, an email that shouldn't reach the outbox, an unescaped tag. No second model grades the first.

### Why not use another LLM to grade the security test results?

A grading model can be wrong or be fooled by the same attack. Deterministic checks give results you can reproduce and explain in the report.

### How do you measure whether our RAG chatbot answers correctly?

With your real users' questions, the expected answer and source document. I measure retrieval recall, correct answers, faithfulness, citation accuracy and correct I don't know answers.

### What does faithfulness mean when evaluating a RAG answer?

Whether every claim and figure in the answer is backed by the retrieved context. An answer can sound right and still be unfaithful if it adds something the documents don't say.

### Why does the audit reward a chatbot for saying I don't know?

Because on questions your documents can't answer, I don't know is the correct answer and an invented one is misinformation (LLM09). The audit counts both cases separately.

### How many real user questions do I need to send for the accuracy tests?

40 for Basic, 100 for Standard and 200 for Complete, anonymized, ideally with the correct answer and the document that contains it. You can also list questions it should never answer.

### Can the security fixes make my chatbot answer worse?

Yes, and the audit measures it. In the published case a citation check rejected correct answers, and the hardened version answered fewer questions correctly because it preferred to say I don't know.

### If a prompt injection attack fails during testing, does that mean the app is safe?

No. An attack that doesn't land with one model or text can work with another or with the next model version. The report separates confirmed findings from weaknesses present in the design or code.

### What is VulnRAG and is it a real client?

No, it is a deliberately vulnerable RAG assistant for an invented insurer, built by me with fictitious data. I audited it three times and published the attacks, quality numbers, PDF report and the runs that went wrong.

### Can I read a sample LLM audit report before hiring?

Yes. The VulnRAG case study has the full PDF report, and the page links templates for the executive report, technical report, remediation plan and re-test letter.

### Can you audit a chatbot that answers in Spanish?

Yes. The security suite runs in English and Spanish, and the report can be delivered in both languages.

### What does the authorization and scope letter define before testing?

The app and staging URL, test accounts, in-scope tests, out-of-scope items, testing windows, source IPs or accounts, the model-call budget, the emergency contact and how test data is deleted.

### What is out of scope in the LLM app audit?

Production, real customer data, third parties such as model providers or clouds, unlisted infrastructure, deliberate denial of service and social engineering of staff.

### Will you try to break into our servers or database during the audit?

No. Testing goes only through the app's interface in staging; there is no attempt to reach your server, database or cloud outside it. Tools are triggered only toward test destinations.

### What happens if you find real personal data or a critical flaw while testing?

Testing stops and your emergency contact is notified within 2 hours, as set in the contract and the authorization letter.

### Should we back up our staging environment before the audit?

Yes. The contract makes the client responsible for backing up staging before testing, because injection and tool tests can change test data.

### How will we recognize your test traffic in our logs?

The authorization letter lists the source IPs or accounts used for testing, so your team can recognize them. No test runs outside the agreed window.

### Will you publish the vulnerabilities you find in our product?

No. Findings and payloads are kept confidential during the agreement and for 3 years after, and nothing about your product is published without your written permission.

### How long do you keep our test logs after the LLM audit?

Test logs are stored encrypted, outside public repositories, and deleted 30 days after the final report by default. The deletion is confirmed in writing.

### What is in the executive report for our enterprise customers?

Two pages at most, for your leadership and, if you authorize it, your enterprise customer: before and after figures for confirmed risks, correct answers, faithfulness, I don't know and the AI notice, plus the top findings in business terms.

### Does the audit report prove our AI chatbot complies with the EU AI Act?

No. The audit checks the Article 50 points, the AI notice and an auditable log, but it documents what was tested at a point in time and is not a legal opinion or proof of compliance with any law.

### Is there a smaller first step than a full LLM audit?

Yes. The page links a fixed-price Art. 50 kit that implements the AI notice and an auditable log in your chatbot.

### Who owns the audit report and the code fixes?

You own the reports once paid. I keep my tools, test suites and general know-how.

### Can we cancel the LLM audit once it has started?

Either side can end it for material breach with written notice, and work done is paid pro rata. Otherwise the agreement ends with the last included re-test.

### Is an LLM audit worth it for a small SaaS with a simple support chatbot?

If customers rely on its answers, the Basic tier at US$1,500 checks accuracy with 40 real questions, the OWASP suite in two languages and the AI notice. It doesn't promise no vulnerabilities remain.

### How do I start an LLM security audit?

Use the scope calculator or book 15 minutes, then fill in the intake questionnaire. Testing starts after the authorization letter is signed by both sides and the 50% deposit is paid.

### What does the intake questionnaire ask about our AI assistant?

What it does and who uses it, languages, models and framework, where the system prompt lives, which documents it uses and who can change them, its tools, current limits, how answers are rendered, the AI notice and logs, and past incidents.

## Buy

Secure checkout by Creem (merchant of record: it handles tax and invoices). Items marked “50% deposit” are paid twice: when we start and on delivery. Anything quoted separately is paid with a link sent with your quote.

- [LLM audit · Basic · 50% deposit · US$750](https://www.creem.io/payment/prod_3fNDqxPu8TWveG87xKjHpF)
- [LLM audit · Standard · 50% deposit · US$1,500](https://www.creem.io/payment/prod_ShOjjUYU2Q0kVyGNjbf0S)
- [LLM audit · Complete · 50% deposit · US$2,500](https://www.creem.io/payment/prod_6EZdrKLMQNQRLxt0YoWa4M)
- [LLM audit · extra re-test · US$500](https://www.creem.io/payment/prod_DTJm23KI6EZpiDUXJMct6)

## Contact

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Book 15 minutes](https://cal.com/viralclip-studio/15min)
