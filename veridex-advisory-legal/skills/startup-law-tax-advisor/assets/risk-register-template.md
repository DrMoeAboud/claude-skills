# Risk Register — [Venture Name]

> Probability (P) and Impact (I) on a 1-5 scale. Residual = post-mitigation.
> Sweep every category below. Feeds `opinion_builder.py` (`risks` array).

| ID | Category | Description | P | I | Score (P×I) | Mitigation | Owner | Monitoring KPI | Residual |
|----|----------|-------------|---|---|-------------|------------|-------|----------------|----------|
| R1 | Legal | [e.g. missing IP assignment] | 2 | 5 | 10 | [obtain executed assignments] | [Corp counsel] | [% contributors assigned] | Low |
| R2 | Tax | [e.g. flip mistimed → taxable gain] | 3 | 4 | 12 | [time flip pre-value; rollover analysis] | [Tax counsel] | [valuation at flip] | Low-Med |
| R3 | Securities/Regulatory | [wrong/blown exemption] | 2 | 5 | 10 | [verify per investor jurisdiction; file] | [Securities counsel] | [filings on time] | Low |
| R4 | Cross-border / PE | [staff create PE abroad] | 2 | 4 | 8 | [map work locations; substance] | [Tax counsel] | [PE exposure map] | Low-Med |
| R5 | Transfer pricing | [non-arm's-length intercompany] | 2 | 4 | 8 | [TP study; agreements] | [Tax counsel] | [TP docs current] | Low-Med |
| R6 | Governance | [founder dispute / dead equity] | 3 | 3 | 9 | [vesting; USA; deadlock terms] | [Board] | [vesting status] | Low |
| R7 | IP | [prior-employer / open-source claims] | 2 | 4 | 8 | [IP audit; clean-room] | [Corp counsel] | [IP audit done] | Low |
| R8 | Employment | [misclassification; non-compete void] | 2 | 3 | 6 | [correct classification; non-solicit] | [HR/Counsel] | [contracts reviewed] | Low |
| R9 | Immigration | [SUV conditions unmet] | 2 | 4 | 8 | [structure ownership per SUV rules] | [Immigration counsel] | [ownership thresholds] | Low-Med |
| R10 | Reputational | [offshore/banking perception] | 2 | 3 | 6 | [substance; disclosure] | [MP] | [banking onboarding] | Low |
| R11 | Execution / Timing | [round slips; runway] | 3 | 4 | 12 | [milestone plan; bridge] | [CEO] | [months runway] | Med |

**Legend / categories to always sweep:** Legal · Tax · Securities/Regulatory ·
Cross-border/PE · Transfer-pricing · Governance · IP · Employment · Immigration ·
Reputational · Execution/Timing.

_Every risk statement is Opinion-level unless supported by a cited source. Update
residual after each mitigation lands._
