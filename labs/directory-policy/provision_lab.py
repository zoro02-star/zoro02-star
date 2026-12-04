from samba.auth import system_session
from samba.provision import provision
import sys, logging, secrets
provision(logging.getLogger("lab"), system_session(), targetdir=sys.argv[1], realm="LAB.EXAMPLE", domain="LAB", hostname="dc1", serverrole="active directory domain controller", dns_backend="SAMBA_INTERNAL", adminpass=secrets.token_urlsafe(24)+"aA1!", skip_sysvolacl=True)
