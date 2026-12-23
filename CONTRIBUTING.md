# Contributing to Mobile Hosted Server

Thank you for your interest in contributing! Whether you are fixing a bug, improving Termux compatibility, or polishing the Claymorphism UI, your help is welcome.

## Development Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/parvlabs/mobile-hosted-server.git
   cd mobile-hosted-server
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the local development server:
   ```bash
   python run_local.py
   ```
4. Run the test suite:
   ```bash
   python -m unittest discover -s tests -v
   ```

## Guidelines

- **Security First**: Never expose paths outside `shared/` or `public_html/`. Always use `safe_join()` and `@require_token` on mutating endpoints.
- **No Unnecessary Dependencies**: Keep the footprint minimal so it runs smoothly on low-power Android devices in Termux.
- **Claymorphism Spec**: Follow the soft-depth shadow, chunky radius, and warm contrast tokens defined in `index.html`.
- **Commit Messages**: Use clear, descriptive prefixes such as `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, or `chore:`.
