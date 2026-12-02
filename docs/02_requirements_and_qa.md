# Requirements traceability and validation

Analyst-defined requirements for an independent prototype; no client sign-off claimed.

| ID | Requirement | Acceptance evidence |
|---|---|---|
| BR01 | Compare advertising demand within a series | Report page 2, October snapshots and relative changes |
| FR01 | Select comparison group and detail series | Page 2 renders default Industry and IT; full interaction UAT separate |
| FR02 | Review experience wording and title | Page 3 matrix reconciles to 224 observations |
| FR03 | Show AI completion and outcomes separately | Page 4: 100 selected, 20 assessed, 9/7/4 outcomes |
| DR01 | Preserve distinct evidence grains | Model documentation, 17 one-to-many relationships |
| DR02 | Surface unresolved location and wording | Page 6: 31.7% and 91.1% |
| NFR01 | Provide accessible review material | PDF and direct report images prepared; upload pending |
| NFR02 | Avoid publishing raw JD or commercial trial data | Curated aggregate-only release |
| BR02 | Test historical seniority trends | Blocked: comparable new-ad data missing |

## Verification boundary
Final PDF renders all seven pages, including sorted board appendix. Aggregate verification script checks the released data. Static validation of the earlier V2.2 reference source checked key integrity, data bindings and layout bounds; it is not proof of every Desktop interaction. The private research pipeline had 125 passing unit tests; those tests are not included or claimed to have run against this public package. No independent AI accuracy estimate, stakeholder UAT or production deployment.
