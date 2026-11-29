# Security Policy

## Scope

FreeNAS is an independent NAS knowledge base and collection of examples. It is not a NAS operating system and does not provide a hosted service.

Security reports may concern:
- Unsafe commands or deployment examples in this repository.
- Credentials accidentally committed to the repository.
- Vulnerable scripts or example configurations.
- Incorrect permission or network exposure guidance.
- Documentation that could cause data loss.

## Reporting

Please do not publish credentials, exploit details, device identifiers, or private network information in a public issue.

Use GitHub's private vulnerability reporting / Security Advisories feature for this repository if it is enabled. If it is not available, contact the maintainer through the public profile at https://github.com/AIPMAndy and share only the minimum information needed for triage.

## Response

Reports will be reviewed based on severity, reproducibility, affected versions, and potential data exposure. This is a community project; no guaranteed response time or security support SLA is provided.

## Safe use

- Review scripts before running them.
- Never paste secrets into public issues or pull requests.
- Test destructive commands on disposable data first.
- Keep NAS firmware and container images updated.
- Use least privilege and independent backups.
