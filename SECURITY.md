# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| `main`  | :white_check_mark: |

## Security Architecture

Mobile Hosted Server is designed for private local networks (LAN) and authenticated remote tunnels:

- **Sandboxed File Access**: All file manager operations are strictly confined to `shared/` using `safe_join()` to prevent path traversal (`../`, absolute paths, or symlink escapes).
- **Static Site Isolation**: Public static hosting is isolated to `public_html/`.
- **Secret Exclusion**: `.token`, `.pin`, `logs/`, and runtime configuration files are stored outside `shared/` and are ignored by Git.
- **Token & PIN Auth**: Mutating API routes require `Authorization: Bearer <token>` verified with `secrets.compare_digest()`.
- **No Arbitrary Command Execution**: Server control actions are restricted to a fixed whitelist (`start|stop|restart` for `web|api|ssh|all`).

## Reporting a Vulnerability

If you discover a security vulnerability, please **do not** open a public issue with exploit details. Instead, contact the maintainer privately via GitHub Security Advisories or repository contact channels with steps to reproduce.
