## Incident #1 - Detected 2026-12-17T04:29:07+00:00


| Device | Code | Item | Expected | Actual |
|---|---|---|---|---|

| R1-029 | GS-01 | hostname | R1-029 | R1-029# |

| R1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |

| CORE-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S1-029 | GS-01 | hostname | S1-029 | S1-029# |

| S1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S2-029 | GS-01 | hostname | S2-029 | S2-029# |

| S2-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S3-029 | GS-01 | hostname | S3-029 | S3-029# |

| S3-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S4-029 | GS-01 | hostname | S4-029 | S4-029# |

| S4-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

| S5-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous |

## Incident #1 - Detected 2026-12-17T04:29:27+00:00


| Device | Code | Item | Expected | Actual |
|---|---|---|---|---|

| R1-029 | GS-01 | hostname | R1-029 | R1-029# |

| R1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |

| CORE-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S1-029 | GS-01 | hostname | S1-029 | S1-029# |

| S1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S2-029 | GS-01 | hostname | S2-029 | S2-029# |

| S2-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S3-029 | GS-01 | hostname | S3-029 | S3-029# |

| S3-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S4-029 | GS-01 | hostname | S4-029 | S4-029# |

| S4-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

| S5-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous |

### Remediation attempt 1


Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029

Exit code: 0

PLAY RECAP:

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Remediation attempt 2


Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029

Exit code: 0

PLAY RECAP:

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Remediation attempt 3


Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029

Exit code: 0

PLAY RECAP:

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Escalation

Still drifting after 3 remediation attempts.

## Incident #1 - Detected 2026-12-17T04:54:21+00:00

| Device | Code | Item | Expected | Actual |
|---|---|---|---|---|

| R1-029 | GS-01 | hostname | R1-029 | R1-029# |

| R1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |

| CORE-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S1-029 | GS-01 | hostname | S1-029 | S1-029# |

| S1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S2-029 | GS-01 | hostname | S2-029 | S2-029# |

| S2-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S3-029 | GS-01 | hostname | S3-029 | S3-029# |

| S3-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S4-029 | GS-01 | hostname | S4-029 | S4-029# |

| S4-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

| S5-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous |

### Remediation attempt 1

Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029

Exit code: 0

PLAY RECAP:

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Remediation attempt 2

Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029

Exit code: 0

PLAY RECAP:

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Remediation attempt 3

Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029

Exit code: 0

PLAY RECAP:

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1 - Detected 2026-12-17T05:08:37+00:00

| Device | Code | Item | Expected | Actual |
|---|---|---|---|---|

| R1-029 | GS-01 | hostname | R1-029 | R1-029# |

| R1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |

| CORE-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S1-029 | GS-01 | hostname | S1-029 | S1-029# |

| S1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S2-029 | GS-01 | hostname | S2-029 | S2-029# |

| S2-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S3-029 | GS-01 | hostname | S3-029 | S3-029# |

| S3-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S4-029 | GS-01 | hostname | S4-029 | S4-029# |

| S4-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

| S5-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous |

### Remediation attempt 1

Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029

Exit code: 0

PLAY RECAP:

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1 - Detected 2026-12-17T05:20:24+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|

| R1-029 | GS-01 | hostname | R1-029 | R1-029# |

| R1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |

| CORE-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S1-029 | GS-01 | hostname | S1-029 | S1-029# |

| S1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S2-029 | GS-01 | hostname | S2-029 | S2-029# |

| S2-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S3-029 | GS-01 | hostname | S3-029 | S3-029# |

| S3-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S4-029 | GS-01 | hostname | S4-029 | S4-029# |

| S4-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

| S5-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Ansible exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1 - Detected 2026-12-17T05:32:35+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|

| R1-029 | GS-01 | hostname | R1-029 | R1-029# |

| R1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |

| CORE-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S1-029 | GS-01 | hostname | S1-029 | S1-029# |

| S1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S2-029 | GS-01 | hostname | S2-029 | S2-029# |

| S2-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S3-029 | GS-01 | hostname | S3-029 | S3-029# |

| S3-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S4-029 | GS-01 | hostname | S4-029 | S4-029# |

| S4-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

| S5-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Ansible exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Remediation attempt 2
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Ansible exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1 - Detected 2026-12-17T05:52:59+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|

| R1-029 | GS-01 | hostname | R1-029 | R1-029# |

| R1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |

| CORE-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S1-029 | GS-01 | hostname | S1-029 | S1-029# |

| S1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S2-029 | GS-01 | hostname | S2-029 | S2-029# |

| S2-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S3-029 | GS-01 | hostname | S3-029 | S3-029# |

| S3-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S4-029 | GS-01 | hostname | S4-029 | S4-029# |

| S4-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

| S5-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Ansible exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T06:02:04+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-01 | hostname | R1-029 | R1-029# |
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |
| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |
| S1-029 | GS-01 | hostname | S1-029 | S1-029# |
| S2-029 | GS-01 | hostname | S2-029 | S2-029# |
| S3-029 | GS-01 | hostname | S3-029 | S3-029# |
| S4-029 | GS-01 | hostname | S4-029 | S4-029# |
| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T06:12:08+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-01 | hostname | R1-029 | R1-029# |
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |
| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |
| S1-029 | GS-01 | hostname | S1-029 | S1-029# |
| S2-029 | GS-01 | hostname | S2-029 | S2-029# |
| S3-029 | GS-01 | hostname | S3-029 | S3-029# |
| S4-029 | GS-01 | hostname | S4-029 | S4-029# |
| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T06:16:01+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-01 | hostname | R1-029 | R1-029# |
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |
| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |
| S1-029 | GS-01 | hostname | S1-029 | S1-029# |
| S2-029 | GS-01 | hostname | S2-029 | S2-029# |
| S3-029 | GS-01 | hostname | S3-029 | S3-029# |
| S4-029 | GS-01 | hostname | S4-029 | S4-029# |
| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T06:28:12+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-01 | hostname | R1-029 | R1-029# |
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |
| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |
| S1-029 | GS-01 | hostname | S1-029 | S1-029# |
| S2-029 | GS-01 | hostname | S2-029 | S2-029# |
| S3-029 | GS-01 | hostname | S3-029 | S3-029# |
| S4-029 | GS-01 | hostname | S4-029 | S4-029# |
| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T06:37:21+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-01 | hostname | R1-029 | R1-029# |
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |
| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |
| S1-029 | GS-01 | hostname | S1-029 | S1-029# |
| S2-029 | GS-01 | hostname | S2-029 | S2-029# |
| S3-029 | GS-01 | hostname | S3-029 | S3-029# |
| S4-029 | GS-01 | hostname | S4-029 | S4-029# |
| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T07:11:40+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-01 | hostname | R1-029 | R1-029# |
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |
| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |
| S1-029 | GS-01 | hostname | S1-029 | S1-029# |
| S2-029 | GS-01 | hostname | S2-029 | S2-029# |
| S3-029 | GS-01 | hostname | S3-029 | S3-029# |
| S4-029 | GS-01 | hostname | S4-029 | S4-029# |
| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T07:15:58+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-01 | hostname | R1-029 | R1-029# |
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |
| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |
| S1-029 | GS-01 | hostname | S1-029 | S1-029# |
| S2-029 | GS-01 | hostname | S2-029 | S2-029# |
| S3-029 | GS-01 | hostname | S3-029 | S3-029# |
| S4-029 | GS-01 | hostname | S4-029 | S4-029# |
| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T07:27:43+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

### Remediation attempt 1
- Target: R1-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Remediation attempt 2
- Target: R1-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Remediation attempt 3
- Target: R1-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Escalation
Still drifting after 3 attempts.

## Incident #1
- Detected: 2026-12-17T07:33:58+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

### Remediation attempt 1
- Target: R1-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Remediation attempt 2
- Target: R1-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T07:40:20+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | status unknown/unknown; IP missing; description missing |

### Remediation attempt 1
- Target: R1-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T07:48:15+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

### Remediation attempt 1
- Target: R1-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Remediation attempt 2
- Target: R1-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Remediation attempt 3
- Target: R1-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### Escalation
Still drifting after 3 attempts.

## Incident #1 - Detected 2026-12-17T08:07:01+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|

| R1-029 | GS-01 | hostname | R1-029 | R1-029# |

| R1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

| CORE-029 | GS-01 | hostname | CORE-029 | CORE-029# |

| CORE-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S1-029 | GS-01 | hostname | S1-029 | S1-029# |

| S1-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S2-029 | GS-01 | hostname | S2-029 | S2-029# |

| S2-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S3-029 | GS-01 | hostname | S3-029 | S3-029# |

| S3-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S4-029 | GS-01 | hostname | S4-029 | S4-029# |

| S4-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous; logging synchronous |

| S5-029 | GS-01 | hostname | S5-029 | S5-029# |

| S5-029 | GS-02 | syslog | logging host 10.0.137.131 | logging host 10.0.137.131; logging synchronous |

### Remediation attempt 1
- Target: CORE-029, R1-029, S1-029, S2-029, S3-029, S4-029, S5-029
- Ansible exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S1-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S2-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S4-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S5-029                     : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T08:18:05+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | description missing |

### Remediation attempt 1
- Target: R1-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
R1-029                     : ok=4    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

## Incident #1
- Detected: 2026-12-17T13:58:42+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| R1-029 | GS-03 | Loopback29 | up, 10.29.29.1/32, PROTECTED_BY_GUARDIAN_029 | status down/down; description HACKED_029 |
| CORE-029 | GS-02 | syslog | logging host 10.0.137.131 | missing |
| S3-029 | GS-04 | VLAN | VLAN 529 GUARDIAN_029 | missing |

### Remediation attempt 1
- Target: CORE-029, R1-029, S3-029
- Exit code: 0

```text
PLAY RECAP *********************************************************************
CORE-029                   : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
R1-029                     : ok=5    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
S3-029                     : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   


/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
[WARNING]: Collection cisco.ios does not support Ansible version 2.13.13
[WARNING]: Collection ansible.netcommon does not support Ansible version
2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: To ensure idempotency and correct diff the input configuration lines
should be similar to how they appear if present in the running configuration on
device
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13
[WARNING]: Collection ansible.utils does not support Ansible version 2.13.13

```

### RECOVERED
- Verified: 2026-12-17T14:00:15+00:00
- Time to recover: 93 seconds
- Attempts: 1

## Incident #1
- Detected: 2026-12-17T14:28:10+00:00

| Device | Check | Item | Expected | Actual |
|---|---|---|---|---|
| S3-029 | GS-04 | VLAN | VLAN 529 GUARDIAN_029 | missing |

### Remediation attempt 1
- Target: S3-029
- Exit code: 1

```text

/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
ERROR! the playbook: x.yaml could not be found

```

### Remediation attempt 2
- Target: S3-029
- Exit code: 1

```text

/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
ERROR! the playbook: x.yaml could not be found

```

### Remediation attempt 3
- Target: S3-029
- Exit code: 1

```text

/usr/local/lib/python3.8/dist-packages/ansible/parsing/vault/__init__.py:42: CryptographyDeprecationWarning: Python 3.8 is no longer supported by the Python core team and support for it is deprecated in cryptography. The next release of cryptography will remove support for Python 3.8.
  from cryptography.exceptions import InvalidSignature
ERROR! the playbook: x.yaml could not be found

```

