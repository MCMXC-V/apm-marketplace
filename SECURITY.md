# Security policy

## Reporting a vulnerability

Do not open a public issue for a security problem in a package, a script or
the CI workflow. Instead, use GitHub's private vulnerability reporting
("Security" tab, "Report a vulnerability") on this repository, or contact the
maintainers listed in [.github/CODEOWNERS](.github/CODEOWNERS) directly.

Include the affected package or file, the commit, how to reproduce, and the
impact. Maintainers will acknowledge within three working days during the
exercise.

Examples of what to report:

- a package that exfiltrates data, reads secrets, or acts without the
  approval its `PERMISSIONS.md` promises;
- hidden or obfuscated instructions in a skill;
- a committed credential;
- a CI configuration that exposes secrets or write tokens to pull requests
  from forks.

If you find a committed credential, assume it is compromised: tell the owner
so they can revoke it. Removing it from git history is not enough.

## Supported versions

Only the latest commit on `main`, and the latest version of each package, are
supported.

## Guidance for package authors and consumers

See [docs/supply-chain-security.md](docs/supply-chain-security.md) for version
pinning, lockfiles, integrity checks, permissions, secrets, generated-code
execution and approval before remote or destructive actions.
