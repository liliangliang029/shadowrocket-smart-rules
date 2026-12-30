# Daily Report 2026-12-31 02:21 CST

## Sources
| Source | HTTP | Bytes | Rules | Bad lines |
|---|---|---|---|---|
| GMOogway-direct | 200 | 3647939 | 108520 | 51 |
| GMOogway-proxy | 200 | 947776 | 27104 | 231 |
| poohyeban-China | 200 | 936373 | 26829 | 48 |
| poohyeban-Google | 200 | 32756 | 1141 | 14 |
| poohyeban-OpenAI | 200 | 32400 | 899 | 6 |
| poohyeban-Claude | 200 | 733 | 24 | 0 |
| Vincent-direct | 200 | 2237469 | 0 | 108606 |
| Vincent-proxy | 200 | 611215 | 0 | 27099 |

- Smart-Direct rules: 128156 (incl GEOIP,CN,DIRECT)
- Smart-AI-Proxy rules: 939 (Apple custom 19, AI custom 48, plus poohyeban OpenAI/Claude/Google)
- Conflicts removed from DIRECT (AI/Apple wins): 2
- Exact DIRECT vs general-PROXY overlaps (DIRECT kept, China absolute): 108
- Broad apple.com/icloud.com/cloudflare.com/microsoft.com/google.com suffix rules: excluded
- DeepSeek: DIRECT (domestic, per spec)
- Status: OK
