---
title: "Consolidamento routes in Laravel | Lesson #21"
id: kLE6NQ_j3vo
course: laravel-13-vue-3
topic: spa-auth
source: https://www.youtube.com/watch?v=kLE6NQ_j3vo
duration_s: unknown
engine: whisper.cpp Vulkan ggml-small-q5_0 (+ caption term repair)
transcript_sha256: 77fdd22077b68d32533367e984e8ff63dacad332e407cb27d42ba42a11648cd0
segments: 25
---

# Consolidamento routes in Laravel | Lesson #21

Trascrizione completa da audio (ASR). Video: https://www.youtube.com/watch?v=kLE6NQ_j3vo — argomento: `spa-auth`. Generata dai segmenti ASR con riparazione terminologica dalle caption YouTube; verifica umana pending.

[00:00:00] Molto bene ragazzacci oggi faremo una lezione proprio flash per consolidare le rotte lato backhand non ve ne siete neanche accorti ma abbiamo praticamente completato le feature che volevamo sviluppare per la parte backhand è ovvio che quando pensate a un software se siete ancora junior è stata appena iniziando e state studiando sappiate che il software non si completa mai praticamente quindi quando andrete a poi lavorare realmente sì il software si sviluppa con le funzionalità di cui si ha bisogno in quel momento ma per questo bisogna prevenire il più possibile eventuali sviluppi futuri soprattutto al corto termine quindi appena finite lo sviluppo della prima versione applicazione sicuramente appena c'è la fase di test che magari è stato fatto in realtà in produzione dei vostri clienti da lì in poi vedrete che vi faranno sviluppare ritoccare un sacco le vostre applicazioni però facciamo finta che non abbiamo sviluppato le feature per l'applicazione base che andrà poi online quindi

[00:01:00] Allora, all'interno del nostro backend andiamo in routes api.php, se vi andiamo in routes api.php, se vi andiamo in routes api.php, se vi ricordate. che è il file api.php con una nuova versione e lo api.php con una nuova versione e lo api.php con una nuova versione e lo andiamo ad analizzare. ci sono errori altrimenti l'editor che ha l'inter tutto quanto per per il controllo della sintasi del codice non mi sta proponendo nessun errore e sovvorni quindi apposto come vedete allora tutto quello che passa da raut 2 punti 2 punti sono funzioni come ben sapete per creare un nuovo rotta un nuovo url nostro in point in realtà

[00:02:00] il post stai indicando il metodo della richiesta quindi potrebbe essere get post patch delete eccetera la seconda della tipologia di pie che stiamo facendo nel nostro caso che nel pie rest classica ovviamente vi saremo principalmente queste quattro quindi get per prendere dei dati sia che sia un dettaglio di una risorsa sia una lista solitamente e post per la creazione di un nuovo dato put per la modifica completa di una risorsa patch per la modifica parziale di una risorsa delete per eliminare una risorsa ovviamente delete se poi l'ato logica su database eccetera c'è o su un modello meglio ancora c'è il soft delete vuol dire che in realtà la revel lo riconosce come eliminato ma è come se fosse l'interno di un cestino perché all'interno data base rimane quel record avente come modello è un modello che utilizza il software

[00:03:00] delete cosa fa il soft delete? in pratica un campo che è lo standard per l'arave è chiamato deleted underscore et che mette una data un timestamp di quando è stato eliminato meglio messo nel cestino all'interno del back end insomma quando è stato messo nel cestino non sta risorsa diciamo così poi niente vieda di recuperarla per quello c'è soft delete lo appliciamo su modelli e sulle risorse quindi che hanno quello c'è soft delete, lo applichiamo sui modelli e sulle risorse quindi che sui modelli e sulle risorse quindi che sui modelli e sulle risorse quindi che hanno

[00:04:00] di autenticazione con Sanctum, con Laravel Sanctum. Quindi il nostro Laravel Sanctum. Quindi il nostro Laravel Sanctum. Quindi il nostro middleware http request, models, no request, models, no request, models, no provider, services, no http request, models, no request, models, no request, models, no provider, services, no ok Sanctum.php Sanctum.php Sanctum.php Ok, qui trovate la configurazione, tutte

[00:05:00] ok Sanctum.php Sanctum.php Sanctum.php Ok, qui trovate la configurazione, tutte no no no no

[00:06:00] no no no no no no no no che chiama una singola funzione poi. Mentre quando vediamo API resource è una Mentre quando vediamo API resource è una Mentre quando vediamo API resource è una funzioncina che raggruppa praticamente

[00:07:00] chiamo anche lui clients così anche poi il controller eccetera, anche il modello il controller eccetera, anche il modello il controller eccetera, anche il modello come sapete, quindi preferisco sempre chiamo anche lui clients così anche poi il controller eccetera, anche il modello il controller eccetera, anche il modello il controller eccetera, anche il modello come sapete, quindi preferisco sempre avere quel nome lì che mi identifica modello, risorsa

[00:08:00] sola a livello di sintassi, ma poi questa funzione qui API resource sotto questa funzione qui API resource sotto questa funzione qui API resource sotto sta richiamando poi le quattro no no no no no no no no no

[00:09:00] chiave che mi sta identificando in Laravel la funzione di creazione, così Laravel la funzione di creazione, così Laravel la funzione di creazione, così come index mi sta identificando la no no no

[00:10:00] no no no no proprio delle cartelle, invece di creare il pi.php mi creo qui una cartella il pi.php mi creo qui una cartella il pi.php mi creo qui una cartella chiamata API con all'interno clients.php chiamata API con all'interno clients.php chiamata API con all'interno clients.php e che ne so, auth.php eccetera eccetera e che ne so, auth.php eccetera eccetera e che ne so, auth.php eccetera eccetera eccetera projects.php eccetera projects.php eccetera projects.php e ognuno di questi file conterrà solo e

[00:11:00] e che ne so, auth.php eccetera eccetera eccetera projects.php eccetera projects.php eccetera projects.php e ognuno di questi file conterrà solo e capire bene o male eh come funziona Laravel, ma ci sono tante best practice Laravel, ma ci sono tante best practice Laravel, ma ci sono tante best practice che io applicherei a questa applicazione Laravel, ma ci sono tante best practice che io applicherei a questa applicazione

[00:12:00] [Musica]
