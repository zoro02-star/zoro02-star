# Domain logon alert: offline investigation
Run `bash triage.sh events.csv` on Linux. The input is a small, synthetic, ordered export, not a Windows event collector. The user column identifies the account associated with each simplified event; real events have separate subject and target fields.

## Incident note
At 09:00 two failed logons for alex on dc01 preceded a successful logon from the same source by seven seconds. At 09:01:30 a security-group addition appeared. **Decision: escalate for identity review.** Correlation alone does not establish compromise. Request the original 4728 subject, member SID and target group, workstation attribution, logon type, and approved change record before deciding whether to revoke access.

## Connection trace exercise
In a synthetic same-subnet TCP connection, 192.0.2.10:50100 sends SYN to 192.0.2.20:443, receives SYN/ACK, and returns ACK. This establishes TCP, not application authentication. The CSV contains no packet payload, so it cannot prove this connection carried the logons. For a personal capture, record a connection to your own local service and annotate timestamp, direction, flags and application outcome.

## Threat model: workstation → identity service → administrative group
| ATT&CK hypothesis | Evidence to collect | Defensive control |
|---|---|---|
| T1110 Brute Force | Failure frequency and baseline | Rate limits, MFA |
| T1078 Valid Accounts | Successful logon context | Conditional access |
| T1098 Account Manipulation | Group change actor and approvals | Least privilege |
| T1136 Create Account | New account audit events | Alert on unauthorized creation |
| T1484 Domain or Tenant Policy Modification | Policy change history | Separate policy administration |
These are review hypotheses, not observed techniques. Only the first three have related signals in the fixture.

## Linux CLI practice
Use `id`, `ls -l events.csv`, and the script to check identity, permissions and log contents. On a systemd host inspect a known local service with `systemctl status SERVICE`. To complete the AD exercise use a disposable domain, create a test user and group, apply a basic policy, and export its actual audit trail. The fixture is not evidence of an AD deployment.
