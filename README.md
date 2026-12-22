# lukaoramas.com

Site do artista Luka Oramas (EN na raiz; /es /pt /it /fr). Gerado por `gen.py` a partir de `content.py`.

- Editar textos: `content.py` · Gerar: `python3 gen.py --prod` (→ `public/`, que é o que o Vercel publica)
- Formulários: `api/submit.js` (Brevo) · Emails HTML ao visitante: `api/_email.js`
- Vercel → Environment Variables: `BREVO_API_KEY` (obrigatória), `BREVO_LIST_ID` (lista 22:22), `NOTIFY_EMAIL`, `SENDER_EMAIL`
- Fontes (Tenor Sans, Jost) alojadas no próprio site em `assets/fonts` (sem Google Fonts → nada a declarar no RGPD)
