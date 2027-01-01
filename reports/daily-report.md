# Daily Report 2027-01-01 11:39 CST

## Sources
| Source | HTTP | Bytes | Rules | Bad lines |
|---|---|---|---|---|
| GMOogway-direct | 200 | 3649552 | 108567 | 51 |
| GMOogway-proxy | 200 | 948037 | 27112 | 231 |
| poohyeban-China | 200 | 938322 | 26915 | 48 |
| poohyeban-Google | 200 | 32817 | 1143 | 14 |
| poohyeban-OpenAI | 200 | 32400 | 899 | 6 |
| poohyeban-Claude | 200 | 733 | 24 | 0 |
| Vincent-direct | 200 | 2237469 | 0 | 108606 |
| Vincent-proxy | 200 | 611366 | 0 | 27106 |

- Smart-Direct rules: 128181 (incl GEOIP,CN,DIRECT)
- Smart-AI-Proxy rules: 941 (Apple custom 19, AI custom 48, plus poohyeban OpenAI/Claude/Google)
- Conflicts removed from DIRECT (AI/Apple wins): 2
- Exact DIRECT vs general-PROXY overlaps (DIRECT kept, China absolute): 110
- Broad apple.com/icloud.com/cloudflare.com/microsoft.com/google.com suffix rules: excluded
- DeepSeek: DIRECT (domestic, per spec)
- Status: OK
