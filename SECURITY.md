# Security Policy

## Supported Version

| Branch | Status |
| --- | --- |
| `main` (v1.2.x) | Active |
| `< v1.0.0` | Unsupported |

## Built-in Protections

- **Credential Hashing**: Passwords are salted and hashed with Werkzeug before persistence.
- **Role & Ownership Guards**: Admin routes enforce `@admin_required`, and requests/sessions/skills enforce strict participant ownership checks.
- **HTTP Hardening**: Default responses apply `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, and `Referrer-Policy` headers alongside `HttpOnly` and `SameSite=Lax` session cookies.

## Reporting a Security Issue

Please report potential security issues privately to `radhikathiriveedhi@gmail.com` with steps to reproduce and affected routes.
