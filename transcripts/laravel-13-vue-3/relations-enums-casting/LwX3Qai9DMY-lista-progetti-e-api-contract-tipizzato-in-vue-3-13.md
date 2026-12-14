---
title: "Lista progetti e API contract tipizzato in Vue 3 | #13"
id: LwX3Qai9DMY
course: laravel-13-vue-3
topic: relations-enums-casting
source: https://www.youtube.com/watch?v=LwX3Qai9DMY
duration_s: unknown
engine: whisper.cpp Vulkan ggml-small-q5_0 (+ caption term repair)
transcript_sha256: cd2867b42ee238fcf985695b6f387916cd3b5e57527dbbc537e419cfd4b0c632
segments: 18
---

# Lista progetti e API contract tipizzato in Vue 3 | #13

Trascrizione completa da audio (ASR). Video: https://www.youtube.com/watch?v=LwX3Qai9DMY — argomento: `relations-enums-casting`. Generata dai segmenti ASR con riparazione terminologica dalle caption YouTube; verifica umana pending.

[00:00:00] ripartiamo con il nostro frontend, oggi vedremo la parte dei progetti andiamo nella nostra cartella src vuse e creiamo un file chiamato project view sarà molto simile a quello dei clients, adesso vediamo cosa cambierà ma non tanto la volta che abbiamo visto lo mounted e reactive ref che riutilizzeremo in quasi tutte le pagine e componenti utilizzeremo il nostro layout, l'http per fare le ricche che abbiamo dichiarato all'interno del nostro file types index.ts cosa faccio qui? nella costante projects metto un ref con l'array dei progetti su clients stessa cosa per i clienti

[00:01:00] per l'inserimento, durante l'inserimento nel form, i valori di default per il form con reactive come al solito client d per selezionare uno dei clienti name description su string status lo prendiamo da project status tipo l'enum, noi abbiamo una serie dei nostri status di default mettiamo draft la nostra funzionale che abbiamo sempre l'od che farà le liste in questo caso ne farà più di una, la lista dei progetti paginata e la lista dei clienti paginata lo possiamo fare in parallelo in questo caso con una promise che appoggiamo in queste due costanti project response e client response vi ricordate sempre di mettere il punto data punto data perché queste qui daranno poi il body originale della response di ogni richiesta quindi dentro il mio array project

[00:02:00] che trovo. Essendo che poi la select del model lo metterò model lo metterò model lo metterò in base all'ID, ovviamente, gli assegno che trovo. Essendo che poi la select del model lo metterò model lo metterò model lo metterò in base all'ID, ovviamente, gli assegno

[00:03:00] facciamo la nostra post che sparerà su epi clients e d del client se vi ricordate la parte di Laravel come avevamo fatto lo standard per la rest epi slash projects quindi da qui poi il server prenderà client d che abbiamo selezionato nella select tutto il resto invece va nel body name, description, status, hourly rate, start debt e deadline e poi se tutto è andato buon fine quindi non ha saltato solo campi input, vediamo anche come funzionano le select. Il v-model va sul funzionano le select. Il v-model va sul funzionano le select. Il v-model va sul tag principale

[00:04:00] solo campi input, vediamo anche come funzionano le select. Il v-model va sul funzionano le select. Il v-model va sul funzionano le select. Il v-model va sul tag principale e qui abbiamo il value della option il valore è dinamico se devo mettervi un valore che è statico semplicemente io tolgo il due punti e lo metto statico e lo prendo come se fosse una stringa ad esso questo client.d se invece faccio i due punti in realtà

[00:05:00] è una prop che poi vedremo meglio c'è un parametro di input che gli dice guarda che il valore di questo qui deve essere il contenuto di client.d ad ogni ciclo cioè ci ritroveremo per esempio se client sono da una cinque l'idi ho una option per ogni client da una cinque con il loro name che stampiamo all'interno dell'option input che abbiamo visto già l'altra volta come direte possiamo mettere anche textarea così come se fossero dei dei tag chiusi potremmo utilizzarli poi li trasformerà quando farà la build dell'applicazione e li trasformerà in textarea a textarea con la chiusura classica qui invece possiamo utilizzare per esempio dei valori statici anche qui non è una best practice perché nel momento in cui aggiungo all'interno del mio enum progestatus si assa aggiungo un altro vuol dire devo mettere mani anche qua quindi poi vedremo come rendere

[00:06:00] dinamica o meglio il modo da agire in un punto solo poi a fine corso applicare tutte queste best practice se senti le cose prima quindi vi model questa volta appoggiamo su status per l'input e qui ci mettiamo proprio i valori quelli ovviamente che sono dentro al type di progestatus ok le nostre tichette l'input per hourly rate ed di type number stavolta numero min step eccetera anche qui possiamo giocare ragazzi quindi abbiamo delle variabili dove decidiamo dinamicamente il valore di step e min stessa cosa possiamo fare due punti e lui automaticamente poi lo prende dal contenuto dell'eventuale variabile che appoggiamo all'interno degli apc doppi questo non cambia nulla solo la questione che un type date stessa cosa anche qui è solito pulsante per fare il submit che deve vedere se deve essere disabilitato

[00:07:00] se lo adding true oppure se client.length è 0 quindi se non ho client rimane disabilitato il pulsante di submit altrimenti dirige verrà un errore lato server no comunque perché non sto inviando client.d durante l'inserimento durante la post e poi qui ti fa un messaggino che in caso in cui non ci sono ancora clienti prima di tutto devi creare i clienti e poi dopo puoi sezionarli dalla set per inserire i progetti altrimenti non puoi inserire i progetti poi facciamo un altro ciclo per i raterlink raterlink abbiamo visto già praticamente un componente da vgs per fare link pulsanti altre robe solamente per link semplici dove cicliamo tutti i progetti e appoggiamo ogni progetto sulla variabile a project solita cosa chi è obbligatorio o progetto possiamo mettere l'id che cambia sempre tu è l'url

[00:08:00] l'H ref praticamente projects slash quando faremo poi la pagina dei progetti per la rotta slash projects dettaglio diciamo di ogni progetto classic gss e poi stampo qui su ogni link all'interno di ogni link il nome del progetto il nome del cliente e lo status del progetto va bene ragazzoli molto semplice anche questa lezioncina va minima e poi prossima lezione torneremo torneremo al nostro magico mondo del back-end con Laravel. Ci vediamo per la back-end con Laravel. Ci vediamo per la back-end con Laravel. Ci vediamo per la prossima lezione. Ciao ragazzacci.
