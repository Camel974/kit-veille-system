# Bouts de JS pour la veille dans Chrome (Claude in Chrome, javascript_tool)

Lecture seule : ces bouts lisent seulement ce que la page affiche (aucun appel à une API interne). 4 pages par lot, 3 à 8 s entre chaque. Si « lues 0/N » : TikTok freine, pause 15 min.

## 1. Google → créateurs TikTok anglophones (dernier mois)
URL : `https://www.google.com/search?q=site:tiktok.com+<requête+en+anglais>&tbs=qdr:m&hl=en&gl=us&num=30`
```js
const seen=new Set();const all=[];document.querySelectorAll('a[href*="tiktok.com/@"]').forEach(a=>{const m=a.href.match(/@([^/]+)\/video\/(\d+)/);if(!m||seen.has(m[1]))return;seen.add(m[1]);all.push(m[1]);});all.join(' ')
```

## 2. Profil TikTok → médiane des 30 dernières + hits (X fois la médiane : 3 en débutant, 5 en avancé)
URL : `https://www.tiktok.com/@<compte>`
```js
const X=3; // 3 en mode débutant, 5 en mode avancé
await new Promise(r=>setTimeout(r,4000));for(let i=0;i<2;i++){window.scrollTo(0,document.body.scrollHeight);await new Promise(r=>setTimeout(r,1800));}
const P=s=>{const m=(s||'').match(/([\d.,]+)\s*([KM])?/);if(!m)return 0;let v=parseFloat(m[1].replace(',','.'));return m[2]=='K'?v*1e3:m[2]=='M'?v*1e6:v;};const now=Date.now()/1000;const vids=[];const seen=new Set();
document.querySelectorAll('[data-e2e="user-post-item"]').forEach(it=>{const a=it.querySelector('a[href*="/video/"]');if(!a)return;const m=a.href.match(/video\/(\d+)/);if(!m||seen.has(m[1]))return;seen.add(m[1]);vids.push({id:m[1],v:P(it.querySelector('[data-e2e="video-views"]')?.innerText),age:Math.round((now-Number(BigInt(m[1])>>32n))/86400)});});
const fol=document.querySelector('[data-e2e="followers-count"]')?.innerText;const s=[...vids].sort((a,b)=>a.age-b.age);const l=s.slice(0,30).map(x=>x.v).sort((a,b)=>a-b);const med=l.length?l[Math.floor(l.length/2)]:0;
const out=s.filter(x=>x.age>=3&&x.age<=60&&x.v>=X*med).sort((a,b)=>b.v-a.v).slice(0,4).map(x=>x.id+' '+x.v+' ('+(x.v/Math.max(med,1)).toFixed(0)+'x) '+x.age+'j');
location.pathname+' | '+fol+' | méd '+med+' | lues '+vids.filter(x=>x.v>0).length+'/'+vids.length+'\n'+out.join('\n')
```

## 3. Recherche TikTok (marche bien en FR) → vidéos récentes ≥ 10 k likes
URL : `https://www.tiktok.com/search/video?q=<requête>` (attendre 4 s : la page charge lentement)
```js
await new Promise(r=>setTimeout(r,4000));for(let i=0;i<3;i++){window.scrollTo(0,document.body.scrollHeight);await new Promise(r=>setTimeout(r,2200));}
const P=s=>{const m=s.match(/(\d+(?:[.,]\d+)?)\s*([KM])(?![a-z])/);if(!m)return 0;const v=parseFloat(m[1].replace(',','.'));return m[2]=='K'?v*1e3:v*1e6;};const now=Date.now()/1000;const out=[];const seen=new Set();
document.querySelectorAll('a[href*="/video/"]').forEach(a=>{if(a.closest('[data-e2e="inbox-list"]'))return;const m=a.href.match(/@([^/]+)\/video\/(\d+)/);if(!m||seen.has(m[2]))return;seen.add(m[2]);const age=Math.round((now-Number(BigInt(m[2])>>32n))/86400);let c=a;for(let i=0;i<6&&c.parentElement;i++){c=c.parentElement;if((c.innerText||'').length>40)break;}const t=(c.innerText||'').replace(/\s+/g,' ').trim();if(age>=3&&age<=60&&P(t)>=10000)out.push(m[1]+'/'+m[2]+' |'+age+'j|'+t.slice(0,60));});
seen.size+' -> '+out.length+'\n'+out.join('\n')
```

## 4. Instagram : grille des reels d'un compte (vues + âge par shortcode)
URL : `https://www.instagram.com/<compte>/reels/` (6-8 s entre deux comptes)
```js
const X=3; // 3 en mode débutant, 5 en mode avancé
await new Promise(r=>setTimeout(r,4000));for(let i=0;i<2;i++){window.scrollTo(0,document.body.scrollHeight);await new Promise(r=>setTimeout(r,2500));}
const A='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';const dec=s=>{let n=0n;for(const c of s.slice(0,11)){n=n*64n+BigInt(A.indexOf(c));}return n;};
const P=s=>{s=(s||'').replace(/(\d)[\s  ](?=\d)/g,'$1');const m=s.match(/([\d.,]+)\s*([KkMm])?/);if(!m)return 0;let v=parseFloat(m[1].replace(',','.'));const u=(m[2]||'').toUpperCase();return u=='K'?v*1e3:u=='M'?v*1e6:v;};
const now=Date.now();const vids=[];const seen=new Set();document.querySelectorAll('a[href*="/reel/"]').forEach(a=>{const m=a.href.match(/reel\/([A-Za-z0-9_-]+)/);if(!m||seen.has(m[1]))return;seen.add(m[1]);vids.push({c:m[1],v:P((a.innerText||'').trim()),age:Math.round((now-(Number(dec(m[1])>>23n)+1314220021721))/864e5)});});
const s=[...vids].sort((a,b)=>a.age-b.age);const l=s.slice(0,30).map(x=>x.v).sort((a,b)=>a-b);const med=l.length?l[Math.floor(l.length/2)]:0;
s.filter(x=>x.age>=3&&x.age<=60&&x.v>=X*med).sort((a,b)=>b.v-a.v).slice(0,5).map(x=>x.c+' '+x.v+' ('+(x.v/Math.max(med,1)).toFixed(0)+'x) '+x.age+'j').join('\n')
```

## 5. Instagram : likes, commentaires, date et légende d'un reel (sans cliquer)
URL : `https://www.instagram.com/reel/<shortcode>/`
```js
(document.querySelector('meta[property="og:description"]')?.content||'?').replace(/\s+/g,' ').slice(0,300)
```

## Pièges
- Ne jamais renvoyer `location.href` d'une page avec des paramètres : l'extension bloque la réponse (« Cookie/query string data »).
- Le JS qui tourne plus de 45 s gèle l'onglet : 8 étapes max par appel, pas de `querySelectorAll('div')` + textContent sur Instagram.
- `navigate` ré-encode les `%3D` des URL YouTube : passer par la puce « Shorts » plutôt que par `sp=`.
