# CoreBank Nexus

A sandbox for dependable integration with simulated core banking systems.

> **Status: live prototype.** Try the [CoreBank Nexus demo](https://corebank-nexus.vercel.app/). This is a fictional, in-memory single-database transaction simulation. It does not connect to a bank or transfer real funds.

## First milestone

Run `python app.py` with Python 3.10 or newer, then open http://127.0.0.1:8005. Run `python -m unittest -v` for tests. The public handler only runs a predefined fictional replay; no real transactions are accepted.

## Progress and evidence

The replay injects a failure after a debit, demonstrates database rollback, retries successfully, repeats the same idempotency key, and checks the ledger and balances. Amounts use integer minor units. The public page and replay were checked on 13 December 2026. This is an isolated SQLite transaction, not a distributed saga. There are no SOAP, gRPC, Kafka, MuleSoft, authentication, persistent database, production controls, independent security review, or benchmarks. The demo uses fictional data only.

<!-- ecosystem-links:start -->
## Explore the ecosystem

[Live portfolio](https://enterprise-ai-portfolio.vercel.app/) · [GitHub profile](https://github.com/harshalDharpure)

The portfolio is live. Individual project repositories may be prototypes or plans; consult each README for its actual status.

### Projects

- [BankOS AI](https://github.com/harshalDharpure/bankos-ai)
- [CreditMind](https://github.com/harshalDharpure/creditmind)
- [FraudGraph](https://github.com/harshalDharpure/fraudgraph)
- [DocuTrust](https://github.com/harshalDharpure/docutrust)
- [OmniBank](https://github.com/harshalDharpure/omnibank)
- [CoreBank Nexus](https://github.com/harshalDharpure/corebank-nexus)
- [InferOS](https://github.com/harshalDharpure/inferos)
- [ModelForge](https://github.com/harshalDharpure/modelforge)
- [EvalOps](https://github.com/harshalDharpure/evalops)
- [SentinelAI](https://github.com/harshalDharpure/sentinel-ai)
- [SecureShip AI](https://github.com/harshalDharpure/secureship-ai)
- [QualityGrid](https://github.com/harshalDharpure/qualitygrid)
- [HealthGuard AI](https://github.com/harshalDharpure/healthguard-ai)
- [FactoryBrain](https://github.com/harshalDharpure/factorybrain)
- [EnterpriseMind](https://github.com/harshalDharpure/enterprisemind)

### Shared repositories

- [Portfolio site source](https://github.com/harshalDharpure/enterprise-ai-portfolio)
- [Shared infrastructure](https://github.com/harshalDharpure/enterprise-ai-infrastructure)
- [Shared SDK](https://github.com/harshalDharpure/enterprise-ai-shared-sdk)
- [GitOps](https://github.com/harshalDharpure/enterprise-ai-gitops)
- [Documentation](https://github.com/harshalDharpure/enterprise-ai-docs)

<!-- ecosystem-links:end -->
