# Directory policy lab · 2026-12-04
A disposable Samba AD directory (LAB.EXAMPLE) was provisioned locally. All changes used its private config, not an existing domain. The log shows the test account, group, read-back of membership, password minimum changing from 7 to 14 and a separate read-back. This is a command audit transcript, not Windows Security Event IDs. No Windows client was joined.

## Hypothesis → test → resolution
Provisioning first reported a missing Windows schema LDF. Installing samba-ad-provision removed that error but exposed a second failure in setsysvolacl. Hypothesis: the container filesystem cannot supply the SYSVOL ACL semantics needed for a full DC. Test: use the Samba provisioning API with skip_sysvolacl on a fresh target. Result: directory creation, membership and password policy operations succeeded. This workaround verifies directory policy only; SYSVOL group-policy distribution was not tested.

## Reproduce
In an isolated Debian sandbox with samba-ad-dc and samba-ad-provision installed, run /usr/bin/python3 provision_lab.py NEW_DIRECTORY. Run the commands in audit.txt with -s NEW_DIRECTORY/etc/smb.conf. Supply a fresh user password interactively. No credentials or directory database are included.
