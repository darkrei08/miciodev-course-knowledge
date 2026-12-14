# Qualità trascrizioni 2026 — caption vs ASR

Metodo (2026-12-14): per ogni video, `ffprobe` durata e tracce audio (esattamente 1 per tutti i 56 video in scope); copertura ASR = ultimo timestamp / durata media; confronto parole ASR vs caption con deduplica incrementale rolling (overlap parola-per-parola tra blocchi consecutivi, reset su blocchi vuoti).

Risultati:
- Fisco 2026 (32): copertura ASR 100% su 32/32; mediana parole ASR/caption 0.75 (range 0.29-0.87). Sotto 0.55 (ASR sparse, caption deduplicate come fonte primaria): ghXb3pxgxE8, i7KqlBRB0qU, FDnVHQqL2LY, Pt4RBgW-hGs, POdJerIBX80. Lo short NpTWNoA6bas (2s) non ha caption ne' parlato.
- Laravel (24): copertura 100% su 24/24; ratio 0.56-0.95. Fonte primaria audio ASR per tutti; nessuna ritrascrizione necessaria (il bug glob riguardava solo il selettore Pinchflat Fisco).
- Bug corretto: la glob `*[{id}]*.mp4` trattava l'ID come classe di caratteri; selettore corretto = match letterale `[id]` nel nome file. Output errati archiviati fuori repo, mai pubblicati.
