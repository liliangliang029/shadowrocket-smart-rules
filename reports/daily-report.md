# Daily Report 2026-12-26 01:33 CST

## Sources
| Source | HTTP | Bytes | Rules | Bad lines |
|---|---|---|---|---|
| GMOogway-direct | 200 | 3629497 | 108049 | 52 |
| GMOogway-proxy | 200 | 941989 | 26950 | 230 |
| poohyeban-China | 200 | 932691 | 26727 | 48 |
| poohyeban-Google | 200 | 32285 | 1123 | 14 |
| poohyeban-OpenAI | 200 | 32400 | 899 | 6 |
| poohyeban-Claude | 200 | 733 | 24 | 0 |
| Vincent-direct | 200 | 2872453 | 108045 | 49 |
| Vincent-proxy | 200 | 766538 | 26834 | 73 |

- Smart-Direct rules: 128062 (incl GEOIP,CN,DIRECT)
- Smart-AI-Proxy rules: 924 (Apple custom 19, AI custom 48, plus poohyeban OpenAI/Claude/Google)
- Conflicts removed from DIRECT (AI/Apple wins): 2
- Exact DIRECT vs general-PROXY overlaps (DIRECT kept, China absolute): 106
- Broad apple.com/icloud.com/cloudflare.com/microsoft.com/google.com suffix rules: excluded
- DeepSeek: DIRECT (domestic, per spec)
- Status: OK
