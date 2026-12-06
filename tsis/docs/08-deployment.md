# T8. Deployment, launch evidence and reflection

## 8.1 Deployment steps
1. Created an InfinityFree account and a hosting account with the free subdomain **daryn.42web.io**.
2. Packed only the release files (6 HTML pages, `favicon.svg`, `.htaccess`, `css/`, `js/`) into `tsis_release.zip`; `docs/`, `tools/`,
   `README.md` and `AGENTS.md` are not deployed.
3. Uploaded the files into `htdocs/` with the InfinityFree File Manager.
4. SSL: InfinityFree protects free subdomains automatically with a system-wide certificate (the SSL page said no request was needed); HTTPS was confirmed working on 06.12.2026.
5. Enabled the HTTP → HTTPS redirect in `.htaccess` after the certificate became active (RV-03).
6. Tested the public URL (T6 live tests) and took screenshots.
7. Second upload (06.12.2026) with fixes D-05…D-08 and the translation review; all 12 live files verified identical to the release copy (`docs/evidence/live-recheck-after-upload-2026-12-06.txt`).

## 8.2 Release record
| Item | Value |
|------|-------|
| Public URL | **https://daryn.42web.io** |
| Launch date | 06.12.2026 |
| Final commit identifier | `5ec8287` (website code; later commits change only report documents) |
| Release tag / archive | `tsis_release.zip` (no git tag) |
| Repository | https://github.com/d-aryn/Software-Engineering (folder `tsis/`) |

## 8.3 Launch screenshots
*(insert)*
- Fig. 8.1 Home page, Kazakh, desktop, address bar with `https://`
- Fig. 8.2 Home page, Russian, desktop
- Fig. 8.3 Home page, English, desktop
- Fig. 8.4 Education page, mobile (360 px)
- Fig. 8.5 Mobile menu open
- Fig. 8.6 Contact page with validation errors
- Fig. 8.7 Custom 404 page
- Fig. 8.8 Files in `htdocs` in the File Manager (no account details visible)

## 8.4 Hosting limitations (observed)
| Limitation | Effect / mitigation |
|------------|---------------------|
| HTTPS was not available at once: right after the first upload `https://daryn.42web.io` returned an empty reply; a little later it worked without any action (the SSL page says free subdomains use a system-wide certificate) | Waited and re-tested; redirect enabled in `.htaccess` afterwards and verified live |
| InfinityFree serves its own anti-bot JavaScript check (`/aes.js`) before the first page view, which sets a cookie | Tools without JavaScript (e.g. `curl`, some validators) receive the check page instead of the site; the privacy statement mentions the host's technical cookie (RV-11) |
| No outgoing PHP mail on the free plan | Contact form uses `mailto:` (DD-02) |
| Shared free hosting: the dashboard showed a notice about unreachable server IP addresses; outages and slow responses are possible | Source kept in GitHub + local copy; can be re-uploaded or moved to another static host |
| Security headers depend on Apache `mod_headers` being available | Verify response headers in DevTools (TC-20); remove the block if it causes a server error |
| The dashboard and File Manager carry advertising | Only on the control panel, not on the website |

## 8.5 Reflection
See section 9 (written by the student).
