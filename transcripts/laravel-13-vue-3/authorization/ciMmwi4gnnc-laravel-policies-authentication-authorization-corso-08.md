---
title: "Laravel Policies: Authentication ≠ Authorization | Corso #08"
id: ciMmwi4gnnc
course: laravel-13-vue-3
topic: authorization
source: https://www.youtube.com/watch?v=ciMmwi4gnnc
duration_s: unknown
engine: whisper.cpp Vulkan ggml-small-q5_0 (+ caption term repair)
transcript_sha256: 60d89e6bd2ca410ee51270f176a53d1e10127720e8f8e6172c8760035a28276b
segments: 10
---

# Laravel Policies: Authentication ≠ Authorization | Corso #08

Trascrizione completa da audio (ASR). Video: https://www.youtube.com/watch?v=ciMmwi4gnnc — argomento: `authorization`. Generata dai segmenti ASR con riparazione terminologica dalle caption YouTube; verifica umana pending.

[00:00:00] molto bene signori oggi mini lezione sulle Polisys, andiamo un pochino come funziona è veramente semplicissima abbiamo già visto i gate nella scorsa lezione quindi continuiamo a parlare di permessi e visibilità allora le Polisys sono praticamente quello che vanno a completare un po la logica dei gate i gate come abbiamo visto agiscono più che altro sul un utente può agire su una certa risorsa, una tipologia di risorsa per esempio sui clienti o sui progetti in generale a livello globale può per esempio inserire un progetto che questo è un gate la polis invece va ad agire sul specifico modello quindi non sto dicendo solo che può modificare i progetti ma può modificare il progetto con i 5 10 15 per esempio ok come si fa a gestire questa cosa qui partiamo con il nostro amico artisan a lanciare il nostro comandino che ci velocizza un po la generazione dei file utili

[00:01:00] ci spostiamo sempre sulla parte di epi che lanciamo php artisan make 2 punti polis di stavolta nome della polis di stavolta utilizziamo come standard nome del modello in camel case e con il suffisso polisi meno meno model client quindi vai a agire sul modello client li stiamo dicendo vai ok e lui ti dice guarda che ho creato questo file app polisys agire sul modello client, gli stiamo dicendo. questo file app policies \{{}slash} client policy \{{}punto} PHP". policy \{{}punto} PHP". policy \{{}punto} PHP". Via questo.

[00:02:00] tutta la logica semplicemente qui diamo quelle regole lì dove per visualizzare per esempio un cliente l'user id all'interno del record client database deve essere uguale a quello dello user id che ti sto passando che vuoi sarà quello dell'utente logato ok quindi questo per la parte di view stessa cosa per update stessa cosa per delete vedete i nomi delle funzioni questi qui sono quelle chiavi modificare più nulla. Questo gate sta facendo in modo che Laravel prima di facendo in modo che Laravel prima di facendo in modo che Laravel prima di fare l'operazione

[00:03:00] logato può visualizzare un cliente specifico se sì dev'è vedere se ci sono delle polisi ok e quindi andrà a vedere che c'è client policy che è collegato tramite modello vedete che il modello come secondo parametro di tipo client e quindi andrà a vedere la funzione che abbiamo indicato nella chiave questi sono degli standard ragazzi come sempre vi faccio vedere gli standard io più esiste sì esiste è la regola questa semplicemente tutto qui ragazzi quindi da questo momento in poi ogni cliente ogni utente potrà andare a visualizzare modificare o eliminare solo i propri clienti ok stessa cosa poi agiremo dai clienti ai progetti ai progetti alle lavorazioni dai utenti ai clienti alle fatture ai preventivi eccetera eccetera quindi con questa logica qui molto semplice possiamo cambiare

[00:04:00] in questo punto singolarmente per cambiare eventuali logiche abbiamo automaticamente tutta la parte di client controller già predisposta non dobbiamo modificare nient'altro tutto qui per eventuali altre funzioni possiamo ovviamente aggiungere anche altri tipi di chiavi ricordiamoci che questa sempre nome della funzione della relativa policy che metteremo ok e in questo modo possiamo gestire i permessi a livello di specifico modello sentiamo alla prossima lezione E in questo modo possiamo gestire i permessi a livello di specifico modello. permessi a livello di specifico modello. permessi a livello di specifico modello. Ci vediamo alla prossima lezione che
