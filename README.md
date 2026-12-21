# Samsara — FedRAMP public information

This repository hosts Samsara's public FedRAMP information for the **Samsara Connected Operations Cloud (COC)** in both machine-readable and human-readable formats, as required by the FedRAMP Consolidated Rules for 2026 (CDS-CSO-PUB, Public Information).

**Machine-readable file:** [`samsara-fedramp-certification-package-overview.json`](./samsara-fedramp-certification-package-overview.json)
Conforms to the [FedRAMP Certification Package Overview schema](https://fedramp.gov/schemas/fedramp-certification-package-overview-schema-2026-06-24.json). Served as JSON at `https://cdn.jsdelivr.net/gh/samsarahq/samsara-fr-info@main/samsara-fedramp-certification-package-overview.json`

Version 1.5.0, last updated 2026-12-21. This page is generated from the JSON file by `scripts/render_readme.py`; neither file is edited by hand.

## Cloud service offering

| | |
|---|---|
| Provider | Samsara Inc. |
| Service | Samsara Connected Operations Cloud (COC) |
| FedRAMP ID | FR2700857493 |
| Certification path | FedRAMP 20x, Class A, Program path — certification in progress |
| Service model | SaaS |
| Deployment model | Public Cloud |
| Business categories | Fleet Management, Operations Management |
| UEI | H68QKF2A5XE1 |
| Next ongoing certification report date | 2027-02-28 |
| FedRAMP Recognized independent assessment service | None (Class A does not require an independent assessment) |
| Logo | [samsara-logo.jpg](./samsara-logo.jpg) |

## Service description

The Samsara Connected Operations Cloud is a software-as-a-service platform that connects vehicles, equipment, sites and workers to give customers real-time operational visibility. Samsara IoT devices (vehicle gateways, dash cameras and environmental sensors) send data to the cloud platform, where customers use applications for fleet telematics, video-based safety, equipment monitoring, driver workflows and regulatory compliance through dashboards, alerting, reporting and open APIs. The platform is hosted on Amazon Web Services: AWS is responsible for the physical infrastructure and Samsara for the system deployed on it.

## Services included

| Service | Security category | Available since |
|---|---|---|
| Connected Operations Cloud — fleet telematics, video-based safety, equipment monitoring, driver workflows and compliance applications, with dashboards, alerting, reporting and open APIs | Low | 2021-04-20 |

Not included in the FedRAMP scope: Samsara mobile apps on customer-managed phones, and Samsara's separate EU and Canadian regional deployments.

## Contacts

| Role | Contact |
|---|---|
| Security | Nick Hardy, Senior Director, Security GRC and Program Management — security@samsara.com |
| Sales | Samsara Sales Operations — sales@samsara.com |

## Documentation and trust center

Samsara provides product documentation, administrator guides and API documentation on the public documentation site; security documentation, the FedRAMP Certification Package, the SOC 2 materials and the policies and procedures listing in the trust center.

- **Trust center:** https://security.samsara.com/ — Public materials are on the landing page; for gated documents select Request Access and give your name, organization and business email. FedRAMP and federal agency requesters receive standing access once their organization is verified; other requests are reviewed by Samsara Security GRC within 2 business days.
- **Secure configuration guidance:** SAMSARA-COC Secure Configuration Guidance (version 1.1), on the trust center resources list at https://security.samsara.com/
- **Product website:** https://www.samsara.com/resources/connected-operations

## Maintenance

This information is reviewed and updated by the Samsara Security GRC team at least quarterly, and after any change that affects its accuracy. Questions: security@samsara.com.
