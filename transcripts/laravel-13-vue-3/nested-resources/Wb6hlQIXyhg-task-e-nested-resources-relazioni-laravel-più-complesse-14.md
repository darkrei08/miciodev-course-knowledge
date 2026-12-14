---
title: "Task e Nested Resources: relazioni Laravel più complesse | #14"
id: Wb6hlQIXyhg
course: laravel-13-vue-3
topic: nested-resources
source: https://www.youtube.com/watch?v=Wb6hlQIXyhg
duration_s: unknown
engine: whisper.cpp Vulkan ggml-small-q5_0 (+ caption term repair)
transcript_sha256: 93739a94d0649bbea3aeb2d7beca743e561964aabdc9969c11af0ac21ba733cf
segments: 29
---

# Task e Nested Resources: relazioni Laravel più complesse | #14

Trascrizione completa da audio (ASR). Video: https://www.youtube.com/watch?v=Wb6hlQIXyhg — argomento: `nested-resources`. Generata dai segmenti ASR con riparazione terminologica dalle caption YouTube; verifica umana pending.

[00:00:00] molto molto bene ragazzi torniamo a bomba sulla nostra API Laravel andiamo avanti con il nostro progetto oggi è una lezione un pochino lunga ma leggera dai per non dimenticare quello che abbiamo imparato fino ad adesso con Laravel allora oggi faremo la parte dei task vediamo i task come lavorazioni appartenenti ai progetti quindi ogni progetto potrà avere uno o più task partiamo con il creare tramite artisan e i vari file che ci servono ci spostiamo sempre sulla cartellina freelance desk trattino e piee e lanciamo pkp artisan make model task con la migrazione sempre che migrera al modello e radio migrazione facciamo i file di request quello per l'inserimento per l'update facciamo la risorsa per i valori di ritorno di ogni chiamata e poi facciamo il controller tutto qua via ormai si deve diventare

[00:01:00] come sempre partiamo sempre dalle migrazioni migration andiamo a prendere il nostro file l'ho formati decentemente questa volta installato tutto il pre tier e tutto quanto a che bello andiamo a analizzare pian piano i file che rincollo allora e nella funzione app della creazione quindi della tabella task vediamo il solito e di auto increment chiave primaria for in chi progette e di perché appartiene a un progetto quindi relazione 1 a n con straight cascade d'endelit quando vando eliminò il progetto a cascada vengono eliminati tutte i suoi tasks titolo stringa text description opzionale status riteniamo come stringa

[00:02:00] Dovreste saperlo, comunque è roba SQL, non è roba Laravel, ok? È soltanto per non è roba Laravel, ok? È soltanto per non è roba Laravel, ok? È soltanto per dirvi che la funzionalità decimal, come non è roba Laravel, ok? È soltanto per dirvi che la funzionalità decimal, come

[00:03:00] e ci creiamo qualcosa di molto simile a progestatus dove metteremo gli status però dei task stavolta quindi lo chiamiamo task status e raccomando il nome anche della delle num o della classe a seconda di un controller modello eccetera ricordate di rinominarlo sia internamente sia come nome de file così è facile capire quale file appartiene a quale classe o quale num eccetera mettiamo draft active completed cancelled dovrei mettere anche to do secondo me perché se ho default to do e ci metto un to do ok adesso andiamo a creare il nostro modello abbiamo già il file andiamo a sopra scrivere quello che c'è

[00:04:00] nel modello vediamo questo così ci abbiamo più spazio andiamo a vedere cosa abbiamo fatto allora stiamo importando task status che ci servirà solo il sfarto rigio sapete per i test modello perché un modello questi due per le relazioni tipo bilio stu ed esmeni anche per i task come campi direttamente in tabella vogliamo riempire title description status e le come cast possiamo castare lo status come abbiamo fatto anche per il modello progetti per avere negli status solo e soltanto quelle dichiarano all'interno del file e nun e ora è stimata decimale con due cipri decimali progette è la prima relazione e quindi semplicemente un bilio stu sul modello progette quindi connetterà tramite progette di reazione 1 e

[00:05:00] Project è la prima relazione e quindi semplicemente un belongs to sul modello semplicemente un belongs to sul modello semplicemente un belongs to sul modello project, quindi connetterà tramite per il momento facciamo prù quindi passano possono fare tutti e poi gli diamo le nostre solite regole di validazione quindi il titolo deve essere

[00:06:00] obbligatorio una stringa massimo 255 descrizione e opzionale stringa massimo 10.000 perché un text status required non c'è bisogno di mettere stringa nemmeno il max visto comunque si rifà a quello che c'è all'interno delle num task status le ore stimate al solito e non obbligatorio numerico e minimo zero in modo da avere quantità negative questo è il primo quindi per la creazione di un nuovo task andiamo a fare quello che è l'update task request ok qua abbiamo fatto le danni

[00:07:00] questo è la parte che mi interessa l'update project request quindi estendiamo per il momento store task request quindi abbiamo le stesse funzioni tutto quanto quindi funzionare con le stesse validazioni e la stessa regola di auto rides e poi quel pezzettino che aveva copiato era della risorsa la risorsa anche qui è basso che è abbastanza semplice semplicemente andiamo a ripetere un pochino quello che abbiamo fatto nelle ultime lezioni di lara vel task resource qui ci abbiamo i di title description description status mi raccomando è un enum ricordato di precina velio estimate hours è già castato dal modello quindi lo ritorniamo così come andiamo sulla parte tosta al solito il nostro controller

[00:08:00] quindi facciamo il nostro task controller lo trovate qui dentro il pi task controller ok andiamo a analizzarlo quindi store task request perché utilizzeremo all'interno delle funzioni update stessa cosa task resource per i valori di ritorno modelli project e task sono relazionati e valori di ritorno poi i valori di ritorno. Modelli, project e task che sono Modelli, project e task che sono Modelli, project e task che sono relazionati.

[00:09:00] Quindi vale sia per update che per store, possiamo lasciarla così oppure store, possiamo lasciarla così oppure store, possiamo lasciarla così oppure potremmo dividerli tutti diversamente. Quindi vale sia per update che per store, possiamo lasciarla così oppure store, possiamo lasciarla così oppure store, possiamo lasciarla così oppure potremmo dividerli tutti diversamente. uno standard che valga per tutto. Per il momento lasciamo anche così update su momento lasciamo anche così update su momento lasciamo anche così update su tutto, quindi vuol dire che io c'ho manipolare i modelli di tipo task.

[00:10:00] manipolare i modelli di tipo task. i modelli di tipo task. i modelli di tipo task. Quindi ritorno ritorno ritorno

[00:11:00] della variabile che contiene i dati del modello task. Quindi qui task avrà modello task. Quindi qui task avrà modello task. Quindi qui task avrà sempre stessa controllo identico di update per il gate e poi facciamo il delete che elimina effettivamente il record database e ritorniamo al solito corpo vuoto con 204 che è stato eliminato correttamente andiamo sulle rotte queste possiamo chiudere tutti API.php all'interno delle rotte

[00:12:00] API.php, all'interno delle rotte API.php, all'interno delle rotte eh mi servono più che altro avere i task di un singolo progetto quindi questa index qua ha questa particolarità in rispetto a quelle che abbiamo già fatto e stessa cosa per l'inserimento li metto direttamente nella rotta il progette di facendo la post così lui sa quale progette di utilizzare tutta la modifica in questo caso non c'è bisogno basta avere l'ID del task da modificare poi non dobbiamo dirgli di che progetto lo sa già da solo perché sul sul record database

[00:13:00] non mi conviene in questo caso utilizzare API resource utilizzare API resource utilizzare API resource come abbiamo fatto qui, no? Quindi se io assolutamente farlo, quindi faccio API resource vale parlo così dichiarativo e via va bene ragazzoli lanciamo via HP artisan migrate per controllare che migrazioni sia un apposto HP artisan migrate e lui farà come sempre tutto quello che non ha già fatto che non si è segnato ancora database quindi la parte di progett table che ne avevo fatto altra volta è la parte di task table che abbiamo fatto stavolta ci sentiamo alla prossima lezione ciao ragazzacci

[00:14:00] [Musica]
