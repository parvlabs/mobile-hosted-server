# Changelog

All notable changes to **Mobile Hosted Server** will be documented in this file.

## [Unreleased]
- Added `/api/health` and `/api/version` endpoints for uptime monitoring and runtime diagnostics.
- Added `--no-browser` flag to `run_local.py` and guarded `termux-wake-lock` in `start-server.sh`.
- Added `Ctrl+K` / `Cmd+K` keyboard shortcut to focus recursive file search.
- Added `X-Robots-Tag: noindex, nofollow` defense-in-depth header.
- Added automated unit test suite under `tests/`, GitHub Actions CI, and Dependabot configuration.

## [2.0.0] - 2026-11-25
### Added
- **PWA Support**: Added `manifest.json`, Service Worker (`sw.js`), and Claymorphism app icons (`icon-192.png`, `icon-512.png`, `favicon.ico`).
- **File Explorer Power Tools**: Drag-and-drop file/folder uploads, recursive search (`/api/files/search`), multi-select bulk ZIP/move/trash, and in-browser Markdown & PDF viewers.
- **Network Health & Ping Monitor**: Live TCP latency checks to local gateway, `1.1.1.1`, and `8.8.8.8` (`/api/network/ping`).
- **Multi-Site Static Hosting**: Create and manage independent static sub-sites in `public_html/` (`/api/sites`).
- **Scratchpad & Personal Pastebin**: Notes, code snippets, to-do checklists, and links (`/api/notes`).
- **External Cloud Backup Sync**: Rclone integration for Google Drive, Dropbox, Nextcloud, and S3 (`/api/rclone/*`).
- **5 Clay Accent Themes**: Terracotta Cream, Pastel Mint, Lavender Clay, Coral Glow, and Deep Obsidian.

## [1.0.0] - 2026-10-26
### Added
- Initial release with Flask REST API (`api.py`), Claymorphism dashboard (`index.html`), 1-tap QR/6-digit PIN pairing, Cloudflare Tunnel, Tailscale status, DuckDNS DDNS, Cron tasks, and Discord/Telegram alerts.
