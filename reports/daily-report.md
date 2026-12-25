# Daily Report 2026-12-25 10:43 CST

## Sources
| Source | HTTP | Bytes | Rules | Bad lines |
|---|---|---|---|---|
| GMOogway-direct | 200 | 3631625 | 108111 | 52 |
| GMOogway-proxy | 200 | 941799 | 26945 | 230 |
| poohyeban-China | 200 | 932691 | 26727 | 48 |
| poohyeban-Google | 200 | 32285 | 1123 | 14 |
| poohyeban-OpenAI | 200 | 32400 | 899 | 6 |
| poohyeban-Claude | 200 | 733 | 24 | 0 |
| Vincent-direct | 200 | 2874147 | 108107 | 49 |
| Vincent-proxy | 200 | 766378 | 26829 | 73 |

- Smart-Direct rules: 128576 (incl GEOIP,CN,DIRECT)
- Smart-AI-Proxy rules: 2064 (Apple custom 20, AI custom 17, plus poohyeban OpenAI/Claude/Google)
- Conflicts removed from DIRECT (AI/Apple wins): 2
- Exact DIRECT vs general-PROXY overlaps (DIRECT kept, China absolute): 106
- Broad apple.com/icloud.com/cloudflare.com/microsoft.com/google.com suffix rules: excluded
- DeepSeek: DIRECT (domestic, per spec)
- Status: OK
