# Architecture: infrastructure, domain, schemas, decisions

Read from the sources on 30 December 2026.

| Key | Source | Weight |
|---|---|---|
| `ddd` | https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf | Its author's definitions |
| `fowler/<Page>` | `https://martinfowler.com/bliki/<Page>.html` | Experienced opinion |
| `evodb` | https://martinfowler.com/articles/evodb.html | Reported practice |
| `12f/<page>` | `https://12factor.net/<page>` | Opinion, worded as rules |
| `gitops` | https://opengitops.dev/ | A definition, not a duty |
| `k8s` | https://kubernetes.io/docs/concepts/overview/working-with-objects/object-management/ | Manual |
| `tofu` | https://opentofu.org/docs/cli/commands/plan/ | Manual |
| `tf/state` | https://developer.hashicorp.com/terraform/language/state | Manual |
| `tf/drift` | https://developer.hashicorp.com/terraform/tutorials/state/resource-drift | Manual |
| `json/<page>` | `https://json-schema.org/understanding-json-schema/<page>`: `about`, `reference/object` | Guide to a standard |
| `parse` | https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/ | One author's ideal |
| `proto/guide` | https://protobuf.dev/programming-guides/proto3/ | Manual |
| `proto/best` | https://protobuf.dev/best-practices/dos-donts/ | Maker's advice |
| `openapi` | https://spec.openapis.org/oas/v3.1.1.html | Standard |
| `sqlite/<page>` | `https://www.sqlite.org/<page>.html`: `lang_createtable`, `foreignkeys`, `stricttables` | Manual |
| `postgres` | https://www.postgresql.org/docs/current/ddl-constraints.html | Manual |
| `dora/<page>` | `https://dora.dev/capabilities/<page>/` | Research: predicts, doesn't prove |
| `nygard` | https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions | One team's practice |
| `adr` | https://adr.github.io/ | Overview |

**Must**: a manual or standard says so flatly. **Should**: clear advice. **Consider**: the source hedges. The key backs the rule. *Look* (the evidence and the sign of trouble) and *Fix* (the smallest repair) are (ours).

## 1. Infrastructure

- **Declared.** Environments, networking and database setup should be described in versioned files, with no adjustments by hand. *Look:* code that uses a bucket or queue no file declares; a README that says "then click". *Fix:* declare the one resource that would be hardest to rebuild. [fowler/InfrastructureAsCode; dora/version-control]
- **Scripts count.** GitOps wants a described end state, pulled by agents. Fowler accepts scripts. Don't fault a repeatable one (ours). [gitops; fowler/InfrastructureAsCode]
- **Reproducible.** Every dependency should be declared exactly, system tools included. *Look:* no lock file, `latest` tags, tools installed without a version. *Fix:* pin one. [12f/dependencies]
- **Config outside code.** Whatever differs between deploys, credentials above all, should stay out of the source. *Look:* hosts or keys as constants. *Fix:* move one. [12f/config]
- **Same engine.** Development and production should run the same database, in the same version. *Look:* tests on SQLite, production on PostgreSQL. *Fix:* test the queries on the real engine. [12f/dev-prod-parity]
- **Drift.** Hand edits to managed resources can make the tool destroy or recreate them. Preview before applying; `plan -detailed-exitcode` returns 2 when something would change. *Look:* routine use of `-target`, which can hide drift. *Fix:* a scheduled plan that only reports. [tf/drift; tofu; k8s]
- **State.** Terraform state should stay out of git, which can't lock it and may expose its secrets. Saved plans can hold secrets too. *Look:* `*.tfstate` or plan files in the repository or CI artefacts. *Fix:* a remote backend with locking, then new secrets. [tf/state; tofu]

## 2. Domain

- **One language.** Code, talk and documents should use the same words. *Look:* `user`, `member` and `account` for one thing. *Fix:* choose one, note it in a glossary, rename when you next touch the code. [ddd; fowler/UbiquitousLanguage]
- **Boundaries.** One word may mean two things in two contexts, if the border is explicit and something translates. *Look:* a class where each caller uses a different half of the fields; one part reading another's tables. *Fix:* one mapping function at the crossing. [ddd; fowler/BoundedContext]
- **Outsiders stay outside.** When another system's model doesn't suit yours, a layer should translate it into your terms. *Look:* a payment provider's status names inside business rules. *Fix:* one adapter file. [ddd]
- **Rules in one place.** Business rules should be separate from screens, storage and frameworks. *Look:* the same limit checked in a handler, a query and a page. *Fix:* one plain function with a test. [ddd]
- **Aggregates.** Things that must be right together should have one root, be changed through it, and share a transaction. Between aggregates, updates can follow later. State what must always hold as an assertion or a unit test. *Look:* two writes that belong together without a transaction. *Fix:* one function that owns both. [ddd; fowler/DDD_Aggregate]
- **When it is too much.** Evans aims DDD at complex software. Fowler warns that a domain model without behaviour costs plenty and returns nothing. A small project needs shared words, one home per rule and adapters; the other patterns can wait for a problem (ours). [ddd; fowler/AnemicDomainModel]
- **One deployable.** Consider starting with a monolith; Fowler calls his own evidence thin. In any style, parts should be testable and deployable separately. *Look:* two services always released together. *Fix:* a contract test, or merge them. [fowler/MonolithFirst; dora/loosely-coupled-teams]

## 3. Schemas

- **One source of truth.** Copies of a fact can disagree. Keep one, or give a single module the job of syncing them. *Look:* the same type written by hand for server, web and phone; a schema no build step reads. *Fix:* name the master, then generate the rest or compare them in a test. [parse]
- **API and storage apart.** Separate types are advised, since the two needs diverge. A small project can wait until they do (ours). [proto/best]
- **Check at the door.** Input should become a precise type on entry, before anything acts on it. *Look:* raw dictionaries deep in the code, repeated null checks, a write before the last check. *Fix:* one parsing function for one endpoint. Webhooks, settings and stored JSON count as input (ours). [parse]
- **What JSON Schema misses.** It can't express every relation between fields, so code must check the rest. It allows unknown properties, and none is required unless listed. `additionalProperties: false` can't see properties added through `allOf`; `unevaluatedProperties` can. *Look:* objects without `required`. Be strict with requests, but let clients ignore unknown fields in replies (ours). [json/about; json/reference/object]
- **The database holds the line.** Most columns should be `NOT NULL`. `UNIQUE`, `CHECK` and foreign keys cover much of the rest. A `CHECK` lets null through and, in PostgreSQL, must not refer to other rows. *Look:* rules enforced only in code. *Fix:* one constraint, after counting the rows that break it. [postgres; sqlite/lang_createtable]
- **SQLite traps.** Foreign keys must be switched on for each connection. Column types restrict almost nothing unless the table is `STRICT`. Many primary keys accept null. `IF NOT EXISTS` silently keeps an old, different table. *Look:* the connection code and the `CREATE TABLE` lines. [sqlite/foreignkeys; sqlite/stricttables; sqlite/lang_createtable]

## 4. Changing a schema

- **Migrations.** Each change should be a numbered script beside the application code, applied by a tool that records it in the database. *Look:* manual SQL in the docs; old migrations edited. *Fix:* have CI build an empty database from the scripts. [evodb; dora/database-change-management]
- **Expand, migrate, contract.** Add the new form, move everyone over, then remove the old. Stopping before the removal can leave things worse than before. *Look:* a rename or drop shipped with the code that needs it; column pairs nobody finished. *Fix:* split the change, and file the removal as a task. [fowler/ParallelChange]
- **Versions overlap.** Never assume client and server update together. Installed apps and cached pages lag longest (ours). [proto/best]
- **Safe or not, in Protobuf.** Adding a field is safe. A deleted field's number must be reserved and never reused. Types should almost never change. A new enum value is safe in binary, yet can break code that lists every case. In JSON, even a rename can break old readers. [proto/guide; proto/best]
- **API versions.** DORA advises raising the major version when a change breaks clients, at most two live versions, and six months to move. It shows no evidence for those figures, and phone apps may need longer (ours). In OpenAPI, `info.version` is the document's version, not the API's. [dora/loosely-coupled-teams; openapi]
- **Several clients.** Each client's expectations should be tests in the server's CI. *Look:* a server change no client test would notice. *Fix:* replay one recorded request and reply per supported client. [ddd]

## 5. CI as the gate

- **Every commit** should trigger a build and tests, and a broken build comes before other work. [dora/continuous-integration]
- **Enforce the rules above,** cheapest first (ours): install from the lock file; validate schemas and check that generated code is current; run migrations on a fresh database; compare the API schema with the released one; show the infrastructure plan for review. *Look:* checks that report but don't block.
- **Read the plan twice:** in review and just before applying, since the target may have moved. [tofu]
- **Build once.** The package CI made should be the one every environment gets, under a unique release number. [dora/continuous-integration; 12f/build-release-run]

## 6. Decisions

- **Write them down.** One significant decision per short file, in the repository: title, context, decision, status, consequences. Keep a reversed one, marked as superseded. Other templates exist. *Look:* an odd choice with no reason given; a debate that keeps returning. *Fix:* record that one, not the whole history. [nygard; adr]
- **Look before you criticise.** Undoing a choice without knowing its reason can do damage. Search the records, then ask. [nygard]

## Gaps

- Little here is measured. DORA studies teams, so its results may not fit one person's project.
- No source says how small is too small for DDD. That line is our judgement.
- The sources lean on relational databases, Kubernetes and Terraform. Elsewhere, read the platform's manual.
- Security, cost, performance and event schemas aren't covered. For CI time and test balance, see `testing.md`. For maps and diagrams, ask Archie.
