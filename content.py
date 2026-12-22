# Conteúdo do site lukaoramas.com (artista). Línguas: en (raiz), es, pt, it, fr.
LANGS = ["en", "es", "pt", "it", "fr"]
HTML_LANG = {"en": "en", "es": "es", "pt": "pt-PT", "it": "it", "fr": "fr"}
OG_LOCALE = {"en": "en_GB", "es": "es_MX", "pt": "pt_PT", "it": "it_IT", "fr": "fr_FR"}
LANG_NAMES = {"en": "English", "es": "Español", "pt": "Português", "it": "Italiano", "fr": "Français"}

EMAIL = "contact@lukaoramas.com"
NIF = "273653318"
LIVRO = "https://www.livroreclamacoes.pt"
LINKS = {
    "spotify": "https://open.spotify.com/artist/3B9vtJM32oVlx0O2nNModG",
    "apple": "https://music.apple.com/it/artist/luka-oramas/1693846240",
    "youtube": "https://www.youtube.com/@LukaOramas",
    "instagram": "https://www.instagram.com/lukaoramas/",
    "playlist": "https://open.spotify.com/playlist/36xhXDAVpxDTQ1y3rWLTVH",
    "omg": "https://www.omgmusic.pt/",
}
SOCIAL = [("Spotify", "spotify"), ("Apple Music", "apple"), ("YouTube", "youtube"), ("Instagram", "instagram")]

def T(en, es, pt, it, fr):
    return {"en": en, "es": es, "pt": pt, "it": it, "fr": fr}

SIGN = "Escribo canciones para otros. Ahora canto las mías."

S = {
 "nav_home": T("Home", "Inicio", "Início", "Home", "Accueil"),
 "nav_music": T("Music", "Música", "Música", "Musica", "Musique"),
 "nav_about": T("About", "Sobre mí", "Sobre", "Chi sono", "À propos"),
 "nav_store": T("Store", "Tienda", "Loja", "Store", "Boutique"),
 "nav_contact": T("Contact", "Contacto", "Contacto", "Contatti", "Contact"),
 "listen": T("Listen", "Escuchar", "Ouvir", "Ascolta", "Écouter"),
 "watch": T("Watch", "Ver", "Ver", "Guarda", "Regarder"),
 "menu": T("Menu", "Menú", "Menu", "Menu", "Menu"),
 "close": T("Close", "Cerrar", "Fechar", "Chiudi", "Fermer"),
 "sign_tr": T("I write songs for others. Now I sing my own.", "", "Escrevo canções para outros. Agora canto as minhas.", "Scrivo canzoni per gli altri. Ora canto le mie.", "J’écris des chansons pour les autres. Maintenant, je chante les miennes."),
 "hero_kicker": T("Artist · Songwriter · Producer", "Artista · Compositor · Productor", "Artista · Compositor · Produtor", "Artista · Autore · Produttore", "Artiste · Auteur-compositeur · Producteur"),
 "clock_now": T("It’s {t} in Porto.", "Son las {t} en Oporto.", "São {t} no Porto.", "Sono le {t} a Porto.", "Il est {t} à Porto."),
 "clock_left": T("{h} to 22:22.", "Faltan {h} para las 22:22.", "Faltam {h} para as 22:22.", "Mancano {h} alle 22:22.", "Plus que {h} avant 22:22."),
 # último lançamento
 "out_now": T("Out now", "Ya disponible", "Já disponível", "Disponibile ora", "Disponible"),
 "valeria_p": T("A cinematic Latin pop single about summer, memory, Cuba and romance.", "Un single de pop latino cinematográfico sobre el verano, la memoria, Cuba y el amor.", "Um single de pop latino cinematográfico sobre o verão, a memória, Cuba e o amor.", "Un singolo pop latino cinematografico sull’estate, la memoria, Cuba e l’amore.", "Un single pop latino cinématographique sur l’été, la mémoire, Cuba et l’amour."),
 "merengue_p": T("A tropical-electronic groove made for the dance floor, written and performed with Groove Addiction.", "Un groove tropical-electrónico hecho para la pista, compuesto e interpretado con Groove Addiction.", "Um groove tropical-eletrónico feito para a pista, composto e interpretado com Groove Addiction.", "Un groove tropical-elettronico fatto per la pista, scritto e interpretato con i Groove Addiction.", "Un groove tropical-électronique fait pour la piste, écrit et interprété avec Groove Addiction."),
 "buena_p": T("A collaboration with Anselmo Ralph, performed, produced and co-written by Luka Oramas.", "Una colaboración con Anselmo Ralph, interpretada, producida y coescrita por Luka Oramas.", "Uma colaboração com Anselmo Ralph, interpretada, produzida e coescrita por Luka Oramas.", "Una collaborazione con Anselmo Ralph, interpretata, prodotta e co-scritta da Luka Oramas.", "Une collaboration avec Anselmo Ralph, interprétée, produite et co-écrite par Luka Oramas."),
 "as_artist": T("As an artist", "Como artista", "Como artista", "Come artista", "En tant qu’artiste"),
 "discog_h": T("My songs", "Mis canciones", "As minhas canções", "Le mie canzoni", "Mes chansons"),
 "all_spotify": T("Everything on Spotify", "Todo en Spotify", "Tudo no Spotify", "Tutto su Spotify", "Tout sur Spotify"),
 # créditos
 "credits_label": T("Written for others", "Escritas para otros", "Escritas para outros", "Scritte per altri", "Écrites pour d’autres"),
 "credits_h": T("Songwriting credits", "Créditos de composición", "Créditos de composição", "Crediti come autore", "Crédits d’auteur"),
 "credits_p": T("Before singing my own songs, I wrote for other voices across Latin, Lusophone and international pop.", "Antes de cantar mis canciones, escribí para otras voces del pop latino, lusófono e internacional.", "Antes de cantar as minhas canções, escrevi para outras vozes da pop latina, lusófona e internacional.", "Prima di cantare le mie canzoni, ho scritto per altre voci del pop latino, lusofono e internazionale.", "Avant de chanter mes chansons, j’ai écrit pour d’autres voix de la pop latine, lusophone et internationale."),
 "songwriter": T("Songwriter", "Compositor", "Compositor", "Autore", "Auteur"),
 "gold": T("Gold-certified album", "Álbum certificado Oro", "Álbum certificado Ouro", "Album certificato Oro", "Album certifié Or"),
 "gold_p": T("‘Sin Perdón’ feat. Polo Nandez is on the expanded edition of GENESIS, SYRO’s Gold-certified debut album.", "‘Sin Perdón’ feat. Polo Nandez forma parte de la edición ampliada de GENESIS, el álbum debut de SYRO, certificado Oro.", "‘Sin Perdón’ feat. Polo Nandez faz parte da edição expandida de GENESIS, o álbum de estreia de SYRO, certificado Ouro.", "‘Sin Perdón’ feat. Polo Nandez è nell’edizione estesa di GENESIS, l’album di debutto di SYRO certificato Oro.", "‘Sin Perdón’ feat. Polo Nandez figure sur l’édition augmentée de GENESIS, premier album de SYRO certifié Or."),
 "alias": T("Earlier releases may credit me as Luca Oramas, Luca Enzo Oramas or Cubanito.", "Algunos lanzamientos anteriores me acreditan como Luca Oramas, Luca Enzo Oramas o Cubanito.", "Alguns lançamentos anteriores creditam-me como Luca Oramas, Luca Enzo Oramas ou Cubanito.", "Alcune uscite precedenti mi accreditano come Luca Oramas, Luca Enzo Oramas o Cubanito.", "Certaines sorties antérieures me créditent sous Luca Oramas, Luca Enzo Oramas ou Cubanito."),
 "full_playlist": T("Every song with my name on it, in one playlist", "Todas las canciones con mi nombre, en una playlist", "Todas as canções com o meu nome, numa playlist", "Tutte le canzoni con il mio nome, in una playlist", "Toutes les chansons à mon nom, dans une playlist"),
 "see_music": T("All music", "Toda la música", "Toda a música", "Tutta la musica", "Toute la musique"),
 # sessões
 "sessions_label": T("Behind the music", "Detrás de la música", "Por trás da música", "Dietro la musica", "Derrière la musique"),
 "sessions_h": T("The rooms where the records happen", "Las salas donde nacen los discos", "As salas onde nascem os discos", "Le stanze dove nascono i dischi", "Les pièces où naissent les disques"),
 "sessions_p": T("Miami, Madrid, Lisbon and Porto.", "Miami, Madrid, Lisboa y Oporto.", "Miami, Madrid, Lisboa e Porto.", "Miami, Madrid, Lisbona e Porto.", "Miami, Madrid, Lisbonne et Porto."),
 # 22:22 + newsletter
 "hour_h": T("Every song has its hour.", "Cada canción tiene su hora.", "Cada canção tem a sua hora.", "Ogni canzone ha la sua ora.", "Chaque chanson a son heure."),
 "nl_h": T("The 22:22 list", "La lista de las 22:22", "A lista das 22:22", "La lista delle 22:22", "La liste de 22:22"),
 "nl_p": T("New songs before anyone else, live dates and what I don’t post anywhere else. Rarely, at the right time.", "Canciones nuevas antes que nadie, fechas en vivo y lo que no publico en ningún otro sitio. Pocas veces, en el momento justo.", "Canções novas antes de toda a gente, datas ao vivo e o que não publico em mais lado nenhum. Poucas vezes, na hora certa.", "Canzoni nuove prima di tutti, date live e quello che non pubblico da nessun’altra parte. Di rado, al momento giusto.", "Les nouvelles chansons avant tout le monde, les dates live et ce que je ne publie nulle part ailleurs. Rarement, au bon moment."),
 "nl_c": T("I want to receive Luka Oramas emails and I have read the {priv}. I can unsubscribe at any time. *", "Quiero recibir los emails de Luka Oramas y he leído la {priv}. Puedo darme de baja cuando quiera. *", "Quero receber os emails de Luka Oramas e li a {priv}. Posso cancelar a qualquer momento. *", "Voglio ricevere le email di Luka Oramas e ho letto l’{priv}. Posso annullare l’iscrizione quando voglio. *", "Je souhaite recevoir les emails de Luka Oramas et j’ai lu la {priv}. Je peux me désinscrire à tout moment. *"),
 "nl_b": T("Join the list", "Entrar en la lista", "Entrar na lista", "Entra nella lista", "Rejoindre la liste"),
 "nl_ok_t": T("You’re on the list.", "Ya estás en la lista.", "Já estás na lista.", "Sei nella lista.", "Vous êtes sur la liste."),
 "nl_ok": T("Check your inbox: a welcome email is on its way.", "Revisa tu email: va en camino un mensaje de bienvenida.", "Vê o teu email: vai a caminho uma mensagem de boas-vindas.", "Controlla la tua email: sta arrivando un messaggio di benvenuto.", "Regardez vos emails : un message de bienvenue arrive."),
 "nl_pop_h": T("Before you go.", "Antes de irte.", "Antes de ires.", "Prima di andare.", "Avant de partir."),
 # loja
 "store_label": T("Official store", "Tienda oficial", "Loja oficial", "Store ufficiale", "Boutique officielle"),
 "store_h": T("Porto — Havana", "Porto — Havana", "Porto — Havana", "Porto — Havana", "Porto — Havana"),
 "store_p": T("The Road Team wardrobe: pieces born in the studio, on stage and on the road between Porto and Havana. Made to order, in limited quantities.", "La ropa del Road Team: piezas nacidas en el estudio, en el escenario y en la carretera entre Oporto y La Habana. Hechas por encargo, en cantidades limitadas.", "O guarda-roupa da Road Team: peças nascidas no estúdio, no palco e na estrada entre o Porto e Havana. Feitas por encomenda, em quantidades limitadas.", "Il guardaroba della Road Team: capi nati in studio, sul palco e in viaggio tra Porto e L’Avana. Su ordinazione, in quantità limitate.", "La garde-robe de la Road Team : des pièces nées au studio, sur scène et sur la route entre Porto et La Havane. Fabriquées sur commande, en quantités limitées."),
 "store_cta": T("Visit the store", "Ver la tienda", "Ver a loja", "Vai allo store", "Voir la boutique"),
 "order": T("Request this piece", "Pedir esta pieza", "Pedir esta peça", "Richiedi questo capo", "Demander cette pièce"),
 "order_h": T("Order request", "Pedido", "Pedido", "Richiesta d’ordine", "Demande de commande"),
 "order_p": T("Nothing is charged on this site. We will contact you to confirm availability, shipping and payment.", "En esta web no se cobra nada. Te contactaremos para confirmar disponibilidad, envío y pago.", "Neste site não é cobrado nada. Vamos contactar-te para confirmar disponibilidade, envio e pagamento.", "Su questo sito non si paga nulla. Ti contatteremo per confermare disponibilità, spedizione e pagamento.", "Rien n’est facturé sur ce site. Nous vous contacterons pour confirmer la disponibilité, l’envoi et le paiement."),
 "size": T("Size", "Talla", "Tamanho", "Taglia", "Taille"),
 "qty": T("Quantity", "Cantidad", "Quantidade", "Quantità", "Quantité"),
 "address": T("City and country", "Ciudad y país", "Cidade e país", "Città e paese", "Ville et pays"),
 "order_send": T("Send request", "Enviar pedido", "Enviar pedido", "Invia richiesta", "Envoyer la demande"),
 "order_ok": T("Request received. We will get back to you by email within 48 hours.", "Pedido recibido. Te responderemos por email en 48 horas.", "Pedido recebido. Respondemos por email em 48 horas.", "Richiesta ricevuta. Ti risponderemo via email entro 48 ore.", "Demande reçue. Nous vous répondrons par email sous 48 heures."),
 "how": T("How it works", "Cómo funciona", "Como funciona", "Come funziona", "Comment ça marche"),
 "how_steps": [T("Choose your piece and size.", "Elige la pieza y la talla.", "Escolhe a peça e o tamanho.", "Scegli il capo e la taglia.", "Choisissez la pièce et la taille."),
               T("Send the request. No online payment.", "Envía el pedido. Sin pago online.", "Envia o pedido. Sem pagamento online.", "Invia la richiesta. Nessun pagamento online.", "Envoyez la demande. Aucun paiement en ligne."),
               T("We confirm availability and shipping with you.", "Confirmamos contigo disponibilidad y envío.", "Confirmamos contigo disponibilidade e envio.", "Confermiamo con te disponibilità e spedizione.", "Nous confirmons avec vous la disponibilité et l’envoi.")],
 "shipping": T("Prices do not include shipping, which depends on destination.", "Los precios no incluyen el envío, que depende del destino.", "Os preços não incluem portes, que dependem do destino.", "I prezzi non includono la spedizione, che dipende dalla destinazione.", "Les prix n’incluent pas la livraison, qui dépend de la destination."),
 # sobre
 "about_h": T("Havana in the blood. Porto at home.", "La Habana en la sangre. Oporto en casa.", "Havana no sangue. O Porto em casa.", "L’Avana nel sangue. Porto a casa.", "La Havane dans le sang. Porto à la maison."),
 "about_p": [
   T("Luka Oramas is a French-Cuban artist, songwriter and producer based in Porto.", "Luka Oramas es un artista, compositor y productor franco-cubano con base en Oporto.", "Luka Oramas é um artista, compositor e produtor franco-cubano, a viver no Porto.", "Luka Oramas è un artista, autore e produttore franco-cubano che vive a Porto.", "Luka Oramas est un artiste, auteur-compositeur et producteur franco-cubain installé à Porto."),
   T("He wrote for others before singing his own songs: songwriting credits on releases by Anselmo Ralph (featuring Ne-Yo, Rick Ross and Carlos Baute), SYRO, Nuno Ribeiro, LEÏTI, Natalia Nykiel and Mitchell Brunings, with sessions in Miami, Madrid and Lisbon.", "Escribió para otros antes de cantar lo suyo: créditos de composición en lanzamientos de Anselmo Ralph (con Ne-Yo, Rick Ross y Carlos Baute), SYRO, Nuno Ribeiro, LEÏTI, Natalia Nykiel y Mitchell Brunings, con sesiones en Miami, Madrid y Lisboa.", "Escreveu para outros antes de cantar o que é seu: créditos de composição em lançamentos de Anselmo Ralph (com Ne-Yo, Rick Ross e Carlos Baute), SYRO, Nuno Ribeiro, LEÏTI, Natalia Nykiel e Mitchell Brunings, com sessões em Miami, Madrid e Lisboa.", "Ha scritto per altri prima di cantare le sue canzoni: crediti come autore in uscite di Anselmo Ralph (con Ne-Yo, Rick Ross e Carlos Baute), SYRO, Nuno Ribeiro, LEÏTI, Natalia Nykiel e Mitchell Brunings, con sessioni a Miami, Madrid e Lisbona.", "Il a écrit pour d’autres avant de chanter ses propres chansons : crédits d’auteur sur des sorties d’Anselmo Ralph (avec Ne-Yo, Rick Ross et Carlos Baute), SYRO, Nuno Ribeiro, LEÏTI, Natalia Nykiel et Mitchell Brunings, avec des sessions à Miami, Madrid et Lisbonne."),
   T("Now he sings his own songs, in Spanish: Latin pop with a European elegance. His first album, lukaoramas.com, is on its way.", "Ahora canta sus propias canciones, en español: pop latino con elegancia europea. Su primer álbum, lukaoramas.com, está en camino.", "Agora canta as suas próprias canções, em espanhol: pop latina com elegância europeia. O primeiro álbum, lukaoramas.com, está a caminho.", "Ora canta le sue canzoni, in spagnolo: pop latino con eleganza europea. Il suo primo album, lukaoramas.com, è in arrivo.", "Aujourd’hui, il chante ses propres chansons, en espagnol : une pop latine à l’élégance européenne. Son premier album, lukaoramas.com, arrive."),
   T("He is co-founder of OMG — Octavus Music Group — with Chris Louis, and creator of Café con Ron®.", "Es cofundador de OMG — Octavus Music Group — con Chris Louis y creador de Café con Ron®.", "É cofundador da OMG — Octavus Music Group — com Chris Louis e criador do Café con Ron®.", "È co-fondatore di OMG — Octavus Music Group — con Chris Louis e creatore di Café con Ron®.", "Il est cofondateur d’OMG — Octavus Music Group — avec Chris Louis et créateur de Café con Ron®."),
 ],
 "facts": [
   (T("Gold", "Oro", "Ouro", "Oro", "Or"), T("certified album credit", "crédito en álbum certificado", "crédito em álbum certificado", "credito in album certificato", "crédit sur album certifié")),
   (T("12+", "12+", "12+", "12+", "12+"), T("songwriting credits", "créditos de composición", "créditos de composição", "crediti come autore", "crédits d’auteur")),
   (T("3", "3", "3", "3", "3"), T("session cities: Miami, Madrid, Lisbon", "ciudades de sesiones: Miami, Madrid, Lisboa", "cidades de sessões: Miami, Madrid, Lisboa", "città delle sessioni: Miami, Madrid, Lisbona", "villes de sessions : Miami, Madrid, Lisbonne")),
   (T("22:22", "22:22", "22:22", "22:22", "22:22"), T("the hour of every song", "la hora de cada canción", "a hora de cada canção", "l’ora di ogni canzone", "l’heure de chaque chanson")),
 ],
 "omg_p": T("OMG is the independent music company I co-founded with Chris Louis: production, mix, master and distribution for artists.", "OMG es la compañía musical independiente que fundé con Chris Louis: producción, mezcla, máster y distribución para artistas.", "A OMG é a empresa de música independente que fundei com o Chris Louis: produção, mistura, master e distribuição para artistas.", "OMG è la casa musicale indipendente che ho fondato con Chris Louis: produzione, mix, master e distribuzione per artisti.", "OMG est la société musicale indépendante que j’ai cofondée avec Chris Louis : production, mixage, mastering et distribution pour les artistes."),
 "omg_cta": T("Discover OMG", "Conocer OMG", "Conhecer a OMG", "Scopri OMG", "Découvrir OMG"),
 # contacto
 "contact_h": T("Booking, press and collaborations.", "Booking, prensa y colaboraciones.", "Booking, imprensa e colaborações.", "Booking, stampa e collaborazioni.", "Booking, presse et collaborations."),
 "contact_p": T("Tell me about your show, story or song. Every message is read personally.", "Cuéntame tu show, tu historia o tu canción. Leo cada mensaje personalmente.", "Conta-me o teu concerto, a tua história ou a tua canção. Leio cada mensagem pessoalmente.", "Raccontami il tuo concerto, la tua storia o la tua canzone. Leggo ogni messaggio personalmente.", "Parlez-moi de votre concert, de votre histoire ou de votre chanson. Je lis chaque message personnellement."),
 "write": T("Write to me", "Escríbeme", "Escreve-me", "Scrivimi", "Écrivez-moi"),
 "f_name": T("Name", "Nombre", "Nome", "Nome", "Nom"),
 "f_email": T("Email", "Email", "Email", "Email", "Email"),
 "f_phone": T("Phone", "Teléfono", "Telefone", "Telefono", "Téléphone"),
 "f_phone_ph": T("Number", "Número", "Número", "Numero", "Numéro"),
 "f_org": T("Venue, media or company", "Sala, medio o empresa", "Sala, meio ou empresa", "Locale, testata o azienda", "Salle, média ou société"),
 "f_type": T("Subject", "Asunto", "Assunto", "Argomento", "Objet"),
 "f_types": [T("Booking / live show", "Booking / show en vivo", "Booking / concerto", "Booking / live", "Booking / concert"), T("Press / interview", "Prensa / entrevista", "Imprensa / entrevista", "Stampa / intervista", "Presse / interview"), T("Songwriting / production", "Composición / producción", "Composição / produção", "Scrittura / produzione", "Écriture / production"), T("Brand collaboration", "Colaboración con marca", "Colaboração com marca", "Collaborazione con brand", "Collaboration de marque"), T("Other", "Otro", "Outro", "Altro", "Autre")],
 "f_date": T("Date and city (if a show)", "Fecha y ciudad (si es un show)", "Data e cidade (se for concerto)", "Data e città (se è un live)", "Date et ville (si concert)"),
 "f_msg": T("Message", "Mensaje", "Mensagem", "Messaggio", "Message"),
 "f_choose": T("Choose…", "Elige…", "Escolhe…", "Scegli…", "Choisir…"),
 "f_legal": T("I have read the {priv} and the {terms}. *", "He leído la {priv} y los {terms}. *", "Li a {priv} e os {terms}. *", "Ho letto l’{priv} e i {terms}. *", "J’ai lu la {priv} et les {terms}. *"),
 "f_mkt": T("I also want to join the 22:22 list (optional).", "También quiero entrar en la lista de las 22:22 (opcional).", "Também quero entrar na lista das 22:22 (opcional).", "Voglio entrare anche nella lista delle 22:22 (facoltativo).", "Je veux aussi rejoindre la liste de 22:22 (facultatif)."),
 "f_send": T("Send", "Enviar", "Enviar", "Invia", "Envoyer"),
 "f_ok_t": T("Message received.", "Mensaje recibido.", "Mensagem recebida.", "Messaggio ricevuto.", "Message reçu."),
 "f_ok": T("Thank you. I will reply by email within 48 hours.", "Gracias. Te respondo por email en 48 horas.", "Obrigado. Respondo por email em 48 horas.", "Grazie. Ti rispondo via email entro 48 ore.", "Merci. Je vous réponds par email sous 48 heures."),
 "f_need": T("Tick the required box to send.", "Marca la casilla obligatoria para enviar.", "Marca a caixa obrigatória para enviar.", "Spunta la casella obbligatoria per inviare.", "Cochez la case obligatoire pour envoyer."),
 "f_err": T("It didn’t send. Try again or write to contact@lukaoramas.com.", "No se envió. Inténtalo de nuevo o escribe a contact@lukaoramas.com.", "Não foi enviado. Tenta outra vez ou escreve para contact@lukaoramas.com.", "Non è stato inviato. Riprova o scrivi a contact@lukaoramas.com.", "L’envoi a échoué. Réessayez ou écrivez à contact@lukaoramas.com."),
 "priv_link": T("Privacy Policy", "Política de Privacidad", "Política de Privacidade", "Informativa sulla privacy", "Politique de confidentialité"),
 "terms_link": T("Terms", "Términos", "Termos", "Termini", "Conditions"),
 # rodapé e legal
 "follow": T("Follow", "Sígueme", "Segue-me", "Seguimi", "Suivre"),
 "privacy": T("Privacy", "Privacidad", "Privacidade", "Privacy", "Confidentialité"),
 "cookies": T("Cookies", "Cookies", "Cookies", "Cookie", "Cookies"),
 "terms": T("Terms", "Términos", "Termos", "Termini", "Conditions"),
 "legal": T("Legal notice", "Aviso legal", "Aviso legal", "Note legali", "Mentions légales"),
 "cookie_settings": T("Cookie settings", "Ajustes de cookies", "Definições de cookies", "Impostazioni cookie", "Réglages des cookies"),
 "operator": T("Luka Oramas — Independent Professional · NIF 273653318 · Porto, Portugal", "Luka Oramas — Profesional independiente · NIF 273653318 · Oporto, Portugal", "Luka Oramas — Trabalhador Independente · NIF 273653318 · Porto, Portugal", "Luka Oramas — Professionista indipendente · NIF 273653318 · Porto, Portogallo", "Luka Oramas — Professionnel indépendant · NIF 273653318 · Porto, Portugal"),
 "updated": T("Last updated: 22 December 2026.", "Última actualización: 22 de diciembre de 2026.", "Última atualização: 22 de dezembro de 2026.", "Ultimo aggiornamento: 22 dicembre 2026.", "Dernière mise à jour : 22 décembre 2026."),
 "ck_bar_t": T("Cookies", "Cookies", "Cookies", "Cookie", "Cookies"),
 "ck_bar_p": T("Essential cookies keep the site working. Video and analytics only load if you accept.", "Las cookies esenciales hacen funcionar la web. Los vídeos y la analítica solo cargan si aceptas.", "Os cookies essenciais mantêm o site a funcionar. Vídeos e estatística só carregam se aceitares.", "I cookie essenziali fanno funzionare il sito. Video e analisi si caricano solo se accetti.", "Les cookies essentiels font fonctionner le site. Vidéos et mesure d’audience uniquement si vous acceptez."),
 "learn_more": T("Learn more", "Saber más", "Saber mais", "Scopri di più", "En savoir plus"),
 "ck_settings": T("Settings", "Ajustes", "Definições", "Impostazioni", "Réglages"),
 "ck_reject": T("Reject", "Rechazar", "Rejeitar", "Rifiuta", "Refuser"),
 "ck_accept": T("Accept all", "Aceptar todo", "Aceitar tudo", "Accetta tutto", "Tout accepter"),
 "ck_save": T("Save choice", "Guardar elección", "Guardar escolha", "Salva scelta", "Enregistrer"),
 "ck_ess": T("Essential", "Esenciales", "Essenciais", "Essenziali", "Essentiels"),
 "ck_ess_d": T("Language and your cookie choice.", "Idioma y tu elección de cookies.", "Idioma e a tua escolha de cookies.", "Lingua e la tua scelta sui cookie.", "Langue et votre choix de cookies."),
 "ck_an": T("Analytics", "Analítica", "Estatística", "Analisi", "Mesure d’audience"),
 "ck_an_d": T("Anonymous visit statistics.", "Estadísticas anónimas de visitas.", "Estatísticas anónimas de visitas.", "Statistiche anonime delle visite.", "Statistiques de visite anonymes."),
 "ck_mk": T("Embedded media", "Contenido incrustado", "Conteúdo incorporado", "Contenuti incorporati", "Contenus intégrés"),
 "ck_mk_d": T("YouTube and Spotify players.", "Reproductores de YouTube y Spotify.", "Leitores do YouTube e do Spotify.", "Player di YouTube e Spotify.", "Lecteurs YouTube et Spotify."),
 "nf_h": T("This page doesn’t exist.", "Esta página no existe.", "Esta página não existe.", "Questa pagina non esiste.", "Cette page n’existe pas."),
 "nf_p": T("But the songs do.", "Pero las canciones sí.", "Mas as canções sim.", "Ma le canzoni sì.", "Mais les chansons, oui."),
 "back_home": T("Back home", "Volver al inicio", "Voltar ao início", "Torna alla home", "Retour à l’accueil"),
 "desc": T("Luka Oramas: French-Cuban artist, songwriter and producer. Listen to VALÉRIA, see his songwriting credits and join the 22:22 list.", "Luka Oramas: artista, compositor y productor franco-cubano. Escucha VALÉRIA, conoce sus créditos de composición y entra en la lista de las 22:22.", "Luka Oramas: artista, compositor e produtor franco-cubano. Ouve VALÉRIA, conhece os créditos de composição e entra na lista das 22:22.", "Luka Oramas: artista, autore e produttore franco-cubano. Ascolta VALÉRIA, scopri i suoi crediti e entra nella lista delle 22:22.", "Luka Oramas : artiste, auteur-compositeur et producteur franco-cubain. Écoutez VALÉRIA, découvrez ses crédits et rejoignez la liste de 22:22."),
}


S.update({
 "nav_credits": T("Credits", "Créditos", "Créditos", "Crediti", "Crédits"),
 "nav_sessions": T("Sessions", "Sesiones", "Sessões", "Sessioni", "Sessions"),
 "nav_list": T("22:22 list", "Lista 22:22", "Lista 22:22", "Lista 22:22", "Liste 22:22"),
 "explore": T("Explore", "Explora", "Explora", "Esplora", "Explorer"),
 "tile_music": T("VALÉRIA, MERENGUE, BUENA VISTA and what comes next.", "VALÉRIA, MERENGUE, BUENA VISTA y lo que viene.", "VALÉRIA, MERENGUE, BUENA VISTA e o que vem a seguir.", "VALÉRIA, MERENGUE, BUENA VISTA e quello che arriva.", "VALÉRIA, MERENGUE, BUENA VISTA et la suite."),
 "tile_credits": T("Songs written for other voices.", "Canciones escritas para otras voces.", "Canções escritas para outras vozes.", "Canzoni scritte per altre voci.", "Des chansons écrites pour d’autres voix."),
 "tile_sessions": T("Miami, Madrid, Lisbon, Porto.", "Miami, Madrid, Lisboa, Oporto.", "Miami, Madrid, Lisboa, Porto.", "Miami, Madrid, Lisbona, Porto.", "Miami, Madrid, Lisbonne, Porto."),
 "tile_about": T("Havana in the blood. Porto at home.", "La Habana en la sangre. Oporto en casa.", "Havana no sangue. O Porto em casa.", "L’Avana nel sangue. Porto a casa.", "La Havane dans le sang. Porto à la maison."),
 "tile_store": T("Porto — Havana, made to order.", "Porto — Havana, por encargo.", "Porto — Havana, por encomenda.", "Porto — Havana, su ordinazione.", "Porto — Havana, sur commande."),
 "tile_list": T("New songs before anyone else.", "Canciones nuevas antes que nadie.", "Canções novas antes de toda a gente.", "Canzoni nuove prima di tutti.", "Les nouvelles chansons avant tout le monde."),
})

S.update({
 "pop_store_h": T("The Road Team wardrobe.", "La ropa del Road Team.", "O guarda-roupa da Road Team.", "Il guardaroba della Road Team.", "La garde-robe de la Road Team."),
 "pop_store_p": T("Porto — Havana: limited pieces, made to order. No online payment, we confirm everything with you.", "Porto — Havana: piezas limitadas, por encargo. Sin pago online, lo confirmamos todo contigo.", "Porto — Havana: peças limitadas, por encomenda. Sem pagamento online, confirmamos tudo contigo.", "Porto — Havana: capi limitati, su ordinazione. Nessun pagamento online, confermiamo tutto con te.", "Porto — Havana : pièces limitées, sur commande. Aucun paiement en ligne, nous confirmons tout avec vous."),
 "pop_soc_h": T("Stay close to the music.", "Quédate cerca de la música.", "Fica perto da música.", "Resta vicino alla musica.", "Restez près de la musique."),
 "pop_soc_p": T("Follow me where the new songs land first.", "Sígueme donde llegan primero las canciones nuevas.", "Segue-me onde as canções novas chegam primeiro.", "Seguimi dove arrivano prima le canzoni nuove.", "Suivez-moi là où les nouvelles chansons arrivent en premier."),
 "follow_on": T("Follow on", "Seguir en", "Seguir no", "Segui su", "Suivre sur"),
 "subscribe_yt": T("Subscribe on", "Suscribirme en", "Subscrever no", "Iscriviti su", "S’abonner sur"),
 "later": T("Not now", "Ahora no", "Agora não", "Non ora", "Pas maintenant"),
})

S.update({
 "bag": T("Bag", "Bolsa", "Saco", "Borsa", "Panier"),
 "add_bag": T("Add to bag", "Añadir a la bolsa", "Adicionar ao saco", "Aggiungi alla borsa", "Ajouter au panier"),
 "added": T("Added", "Añadido", "Adicionado", "Aggiunto", "Ajouté"),
 "bag_empty": T("Your bag is empty.", "Tu bolsa está vacía.", "O teu saco está vazio.", "La tua borsa è vuota.", "Votre panier est vide."),
 "bag_shop": T("See the store", "Ver la tienda", "Ver a loja", "Vai allo store", "Voir la boutique"),
 "remove": T("Remove", "Eliminar", "Remover", "Rimuovi", "Retirer"),
 "subtotal": T("Subtotal", "Subtotal", "Subtotal", "Subtotale", "Sous-total"),
 "bag_note": T("Shipping not included. Nothing is charged now: we confirm availability, shipping and payment with you by email.", "Envío no incluido. No se cobra nada ahora: confirmamos contigo disponibilidad, envío y pago por email.", "Portes não incluídos. Não é cobrado nada agora: confirmamos contigo disponibilidade, envio e pagamento por email.", "Spedizione esclusa. Ora non si paga nulla: confermiamo con te disponibilità, spedizione e pagamento via email.", "Livraison non incluse. Rien n’est facturé maintenant : nous confirmons avec vous la disponibilité, l’envoi et le paiement par email."),
 "your_details": T("Your details", "Tus datos", "Os teus dados", "I tuoi dati", "Vos coordonnées"),
 "f_street": T("Address", "Dirección", "Morada", "Indirizzo", "Adresse"),
 "f_zip": T("Postcode", "Código postal", "Código postal", "CAP", "Code postal"),
 "f_city": T("City", "Ciudad", "Cidade", "Città", "Ville"),
 "f_country": T("Country", "País", "País", "Paese", "Pays"),
 "bag_ok_t": T("Request sent.", "Pedido enviado.", "Pedido enviado.", "Richiesta inviata.", "Demande envoyée."),
 "bag_ok": T("Check your email: you’ll find a copy of your request. We reply within 48 hours.", "Revisa tu email: tienes una copia de tu pedido. Respondemos en 48 horas.", "Vê o teu email: tens lá uma cópia do teu pedido. Respondemos em 48 horas.", "Controlla la tua email: trovi una copia della richiesta. Rispondiamo entro 48 ore.", "Consultez vos emails : vous y trouverez une copie de votre demande. Nous répondons sous 48 heures."),
})

S.update({
 "oa_label": T("ORAMAS AUDIO · plugins", "ORAMAS AUDIO · plugins", "ORAMAS AUDIO · plugins", "ORAMAS AUDIO · plugin", "ORAMAS AUDIO · plugins"),
 "oa_h": T("Habana 2A", "Habana 2A", "Habana 2A", "Habana 2A", "Habana 2A"),
 "oa_sub": T("Optical compressor · VST3", "Compresor óptico · VST3", "Compressor ótico · VST3", "Compressore ottico · VST3", "Compresseur optique · VST3"),
 "oa_p": T("The compressor I use on my own vocals, now as a plugin. Smooth optical compression that keeps the voice dense and forward, with an analogue-style character that grows as it works harder.",
           "El compresor que uso en mis propias voces, ahora como plugin. Compresión óptica suave que mantiene la voz densa y al frente, con un carácter analógico que crece cuanto más trabaja.",
           "O compressor que uso nas minhas próprias vozes, agora em plugin. Compressão ótica suave que mantém a voz densa e à frente, com um carácter analógico que cresce quanto mais trabalha.",
           "Il compressore che uso sulle mie voci, ora come plugin. Compressione ottica morbida che tiene la voce densa e in primo piano, con un carattere analogico che cresce più lavora.",
           "Le compresseur que j’utilise sur mes propres voix, désormais en plugin. Une compression optique douce qui garde la voix dense et en avant, avec un caractère analogique qui grandit à mesure qu’il travaille."),
 "oa_feats": [T("Limit / Compress, Gain and Peak Reduction", "Limit / Compress, Gain y Peak Reduction", "Limit / Compress, Gain e Peak Reduction", "Limit / Compress, Gain e Peak Reduction", "Limit / Compress, Gain et Peak Reduction"),
              T("Hi Freq: shapes what the compressor listens to, not the EQ", "Hi Freq: cambia lo que escucha el compresor, no la ecualización", "Hi Freq: muda o que o compressor ouve, não a equalização", "Hi Freq: cambia ciò che ascolta il compressore, non l’EQ", "Hi Freq : change ce qu’écoute le compresseur, pas l’égalisation"),
              T("Dry / Wet mix for parallel compression", "Mezcla Dry / Wet para compresión en paralelo", "Mistura Dry / Wet para compressão em paralelo", "Mix Dry / Wet per la compressione parallela", "Mix Dry / Wet pour la compression parallèle"),
              T("VU meter: gain reduction, +4 and +10", "Vúmetro: reducción de ganancia, +4 y +10", "VU meter: redução de ganho, +4 e +10", "VU meter: riduzione di guadagno, +4 e +10", "VU-mètre : réduction de gain, +4 et +10")],
 "oa_soon": T("Coming soon", "Muy pronto", "Em breve", "In arrivo", "Bientôt"),
 "oa_wait_p": T("Join the waitlist and be the first to know when it launches.", "Entra en la lista de espera y sé el primero en saber cuándo sale.", "Entra na lista de espera e sê o primeiro a saber quando sai.", "Entra nella lista d’attesa e sii il primo a sapere quando esce.", "Rejoignez la liste d’attente et soyez le premier informé de la sortie."),
 "oa_c": T("I want to be notified when Habana 2A launches and I have read the {priv}. *", "Quiero recibir el aviso cuando salga Habana 2A y he leído la {priv}. *", "Quero ser avisado quando o Habana 2A sair e li a {priv}. *", "Voglio essere avvisato quando esce Habana 2A e ho letto l’{priv}. *", "Je veux être prévenu de la sortie de Habana 2A et j’ai lu la {priv}. *"),
 "oa_b": T("Join the waitlist", "Entrar en la lista", "Entrar na lista", "Entra nella lista", "Rejoindre la liste"),
 "oa_ok_t": T("You’re on the waitlist.", "Ya estás en la lista.", "Já estás na lista.", "Sei nella lista.", "Vous êtes sur la liste."),
 "oa_ok": T("We’ll email you as soon as Habana 2A is available.", "Te escribiremos en cuanto Habana 2A esté disponible.", "Escrevemos-te assim que o Habana 2A estiver disponível.", "Ti scriveremo appena Habana 2A sarà disponibile.", "Nous vous écrirons dès que Habana 2A sera disponible."),
 "wardrobe": T("Wardrobe", "Ropa", "Roupa", "Abbigliamento", "Vêtements"),
})

RELEASES = [
 {"slug": "valeria", "title": "VALÉRIA", "who": "Luka Oramas", "year": "2026", "img": "rel-valeria", "p": "valeria_p",
  "links": [("Spotify", "https://open.spotify.com/track/3gkLtWM65HrpSDmvWC9X1P"), ("YouTube", "https://youtu.be/Pv8SIjFgLe4")]},
 {"slug": "merengue", "title": "MERENGUE", "who": "Luka Oramas × Groove Addiction", "year": "2026", "img": "rel-merengue", "p": "merengue_p",
  "links": [("Spotify", "https://onerpm.link/merenguesingle"), ("YouTube", "https://youtu.be/rweUVNKxOHE")]},
 {"slug": "buena-vista", "title": "BUENA VISTA", "who": "Luka Oramas × Anselmo Ralph", "year": "2025", "img": "rel-buena-vista", "p": "buena_p",
  "links": [("Spotify", LINKS["spotify"])]},
]

CREDITS = [
 ("WRITINGS ON THE WALL", "Anselmo Ralph feat. Ne-Yo", "2024", "cr-writings"),
 ("SOLA", "Anselmo Ralph feat. Rick Ross & Soge Culebra", "2023", "cr-sola"),
 ("MIL Y UNA NOCHES", "Anselmo Ralph & Carlos Baute", "2023", "cr-mil-y-una"),
 ("SIN PERDÓN", "SYRO × Polo Nandez · Sony Music Portugal", "2022", "cr-sin-perdon"),
 ("CHIKITA MALA", "Ir Sais & Anselmo Ralph · Sony Music Latin", "2022", "cr-chikita"),
 ("VIBE", "Anselmo Ralph, Nenny & Nelson Freitas", "2025", "cr-vibe"),
 ("PENELOPE", "LEÏTI · Universal Music Spain", "2026", "cr-penelope"),
 ("REINA DEL FLOW", "Anselmo Ralph & Chris Marshall", "", "cr-reina"),
 ("MORRER POR TI", "Nuno Ribeiro", "", "cr-morrer"),
 ("DO IT AGAIN", "Natalia Nykiel", "", "cr-do-it-again"),
 ("LIFE CAN BE SO NICE", "Mitchell Brunings", "", "cr-life"),
 ("DEPOIS DAS 7", "Anselmo Ralph", "2025", ""),
]

SESSIONS = [
 ("ss-05", "Peermusic Española Studios", "Madrid", "Anselmo Ralph, Rafa Pabón, Kilroi, Edu Monteiro"),
 ("ss-01", "Swag Studio", "Miami", ""),
 ("ss-08", "BMG Spain Studios", "Madrid", "Leiti Sene, Bexnil, Nadddot, Edu Monteiro"),
 ("ss-03", "Panela Rec Latin Studios", "Miami", "Dianna Monteiro"),
 ("ss-04", "Master House Studios", "Miami", ""),
 ("ss-10", "Panela Rec Latin", "Lisboa", "Anselmo Ralph, Ariel & Gonçalo Malafaya"),
 ("ss-02", "OMG Studios", "Porto", ""),
 ("ss-09", "Panela Rec Latin", "Lisboa", "SYRO & Teni Teach"),
 ("ss-13", "PLAY Awards", "Lisboa", ""),
 ("ss-06", "Panela Rec Latin Studios", "Miami", "Flay"),
 ("ss-12", "Panela Rec Latin House", "Miami", "Lauana Prado & Veronica Schulz"),
 ("ss-11", "Panela Rec Latin", "Lisboa", "Paulo Vintém"),
]

PRODUCTS = [
 {"id": "tshirt", "cents": 2780, "name": "T-Shirt Road Team", "price": "€27,80", "img": "mx-tshirt", "sizes": True,
  "p": T("Wide-cut premium tee in heavyweight cotton, for every day, gigs and the road.", "Camiseta premium de corte ancho en algodón grueso, para el día a día, los conciertos y la carretera.", "T-shirt premium de corte largo em algodão de elevada gramagem, para o dia a dia, os concertos e a estrada.", "T-shirt premium a taglio ampio in cotone pesante, per tutti i giorni, i concerti e la strada.", "T-shirt premium coupe ample en coton épais, pour tous les jours, les concerts et la route.")},
 {"id": "polo", "cents": 3340, "name": "Baseball Polo Oramas 24", "price": "€33,40", "img": "mx-polo", "sizes": True,
  "p": T("A relaxed baseball shirt in a cotton blend with the Oramas 24 back print.", "Camisa de béisbol relajada en mezcla de algodón con el Oramas 24 en la espalda.", "Camisa de basebol descontraída em mistura de algodão com o Oramas 24 nas costas.", "Camicia da baseball rilassata in misto cotone con Oramas 24 sulla schiena.", "Chemise de baseball décontractée en coton mélangé avec Oramas 24 au dos.")},
 {"id": "hoodie", "cents": 4820, "name": "Hoodie Road Team", "price": "€48,20", "img": "mx-hoodie", "sizes": True,
  "p": T("Heavyweight premium hoodie for travel and late-night sessions.", "Hoodie premium grueso para viajar y para las sesiones de madrugada.", "Hoodie premium de elevada gramagem para viagens e sessões noite dentro.", "Hoodie premium pesante per i viaggi e le sessioni notturne.", "Hoodie premium épais pour les voyages et les sessions tard dans la nuit.")},
]

LEGAL = {
 "privacy": {
  "title": T("Privacy Policy", "Política de Privacidad", "Política de Privacidade", "Informativa sulla privacy", "Politique de confidentialité"),
  "intro": T("How personal data is collected, used and protected on lukaoramas.com.", "Cómo se recogen, usan y protegen los datos personales en lukaoramas.com.", "Como os dados pessoais são recolhidos, usados e protegidos em lukaoramas.com.", "Come vengono raccolti, usati e protetti i dati personali su lukaoramas.com.", "Comment les données personnelles sont collectées, utilisées et protégées sur lukaoramas.com."),
  "secs": [
   (T("1. Data controller", "1. Responsable del tratamiento", "1. Responsável pelo tratamento", "1. Titolare del trattamento", "1. Responsable du traitement"),
    [T("Luka Oramas — Independent Professional. NIF 273653318. Porto, Portugal. Contact: contact@lukaoramas.com.", "Luka Oramas — Profesional independiente. NIF 273653318. Oporto, Portugal. Contacto: contact@lukaoramas.com.", "Luka Oramas — Trabalhador Independente. NIF 273653318. Porto, Portugal. Contacto: contact@lukaoramas.com.", "Luka Oramas — Professionista indipendente. NIF 273653318. Porto, Portogallo. Contatto: contact@lukaoramas.com.", "Luka Oramas — Professionnel indépendant. NIF 273653318. Porto, Portugal. Contact : contact@lukaoramas.com.")]),
   (T("2. Data collected", "2. Datos recogidos", "2. Dados recolhidos", "2. Dati raccolti", "2. Données collectées"),
    [T("•Name, email and phone number when you fill in a form.", "•Nombre, email y teléfono cuando rellenas un formulario.", "•Nome, email e telefone quando preenches um formulário.", "•Nome, email e telefono quando compili un modulo.", "•Nom, email et téléphone lorsque vous remplissez un formulaire."),
     T("•Your email, if you join the 22:22 list (newsletter), with your consent.", "•Tu email, si entras en la lista de las 22:22 (newsletter), con tu consentimiento.", "•O teu email, se entrares na lista das 22:22 (newsletter), com o teu consentimento.", "•La tua email, se entri nella lista delle 22:22 (newsletter), con il tuo consenso.", "•Votre email, si vous rejoignez la liste de 22:22 (newsletter), avec votre consentement."),
     T("•For booking, press and store requests: organisation, date, city, size, quantity and your message.", "•En solicitudes de booking, prensa y tienda: organización, fecha, ciudad, talla, cantidad y tu mensaje.", "•Em pedidos de booking, imprensa e loja: organização, data, cidade, tamanho, quantidade e a tua mensagem.", "•Per richieste di booking, stampa e store: organizzazione, data, città, taglia, quantità e il tuo messaggio.", "•Pour les demandes de booking, presse et boutique : organisation, date, ville, taille, quantité et votre message."),
     T("•Technical data and consent records; analytics and embedded media only with your consent.", "•Datos técnicos y registro del consentimiento; analítica y contenido incrustado solo con tu consentimiento.", "•Dados técnicos e registo de consentimento; estatística e conteúdo incorporado só com o teu consentimento.", "•Dati tecnici e registro del consenso; analisi e contenuti incorporati solo con il tuo consenso.", "•Données techniques et preuves de consentement ; mesure d’audience et contenus intégrés uniquement avec votre accord.")]),
   (T("3. Purposes and legal bases", "3. Finalidades y bases jurídicas", "3. Finalidades e bases legais", "3. Finalità e basi giuridiche", "3. Finalités et bases légales"),
    [T("Replying to your message and order requests (pre-contractual steps and legitimate interest); sending the newsletter (consent); site security (legitimate interest); invoicing (legal obligation).", "Responder a tu mensaje y a tus pedidos (medidas precontractuales e interés legítimo); enviar la newsletter (consentimiento); seguridad de la web (interés legítimo); facturación (obligación legal).", "Responder à tua mensagem e aos pedidos da loja (diligências pré-contratuais e interesse legítimo); enviar a newsletter (consentimento); segurança do site (interesse legítimo); faturação (obrigação legal).", "Rispondere ai messaggi e alle richieste d’ordine (misure precontrattuali e interesse legittimo); inviare la newsletter (consenso); sicurezza del sito (interesse legittimo); fatturazione (obbligo di legge).", "Répondre à vos messages et demandes de commande (mesures précontractuelles et intérêt légitime) ; envoyer la newsletter (consentement) ; sécurité du site (intérêt légitime) ; facturation (obligation légale).")]),
   (T("4. Processors", "4. Encargados del tratamiento", "4. Subcontratantes", "4. Responsabili del trattamento", "4. Sous-traitants"),
    [T("Hosting (Vercel) and email delivery and newsletter (Brevo). Personal data is never sold.", "Alojamiento (Vercel) y envío de emails y newsletter (Brevo). Los datos personales nunca se venden.", "Alojamento (Vercel) e envio de emails e newsletter (Brevo). Os dados pessoais nunca são vendidos.", "Hosting (Vercel) e invio di email e newsletter (Brevo). I dati personali non vengono mai venduti.", "Hébergement (Vercel) et envoi d’emails et newsletter (Brevo). Les données personnelles ne sont jamais vendues.")]),
   (T("5. Retention", "5. Conservación", "5. Conservação", "5. Conservazione", "5. Conservation"),
    [T("Messages are kept while the conversation lasts; invoicing records for the legal period; newsletter data until you unsubscribe.", "Los mensajes se guardan mientras dura la conversación; la facturación durante el plazo legal; la newsletter hasta que te des de baja.", "As mensagens são guardadas enquanto durar a conversa; a faturação pelo prazo legal; a newsletter até cancelares.", "I messaggi sono conservati per la durata della conversazione; la fatturazione per il periodo di legge; la newsletter fino alla disiscrizione.", "Les messages sont conservés le temps de l’échange ; la facturation pendant la durée légale ; la newsletter jusqu’à désinscription.")]),
   (T("6. Your rights", "6. Tus derechos", "6. Os teus direitos", "6. I tuoi diritti", "6. Vos droits"),
    [T("You can access, correct, erase, restrict or port your data, object and withdraw consent at any time at contact@lukaoramas.com, and complain to the Portuguese authority (CNPD). Every newsletter has an unsubscribe link.", "Puedes acceder, rectificar, suprimir, limitar o portar tus datos, oponerte y retirar el consentimiento en cualquier momento en contact@lukaoramas.com, y reclamar ante la autoridad portuguesa (CNPD). Cada newsletter tiene un enlace para darte de baja.", "Podes aceder, retificar, apagar, limitar ou transferir os teus dados, opor-te e retirar o consentimento a qualquer momento em contact@lukaoramas.com, e apresentar queixa à CNPD. Cada newsletter tem um link para cancelar.", "Puoi accedere, rettificare, cancellare, limitare o portare i tuoi dati, opporti e revocare il consenso in qualsiasi momento a contact@lukaoramas.com, e presentare reclamo all’autorità portoghese (CNPD). Ogni newsletter ha un link per disiscriverti.", "Vous pouvez accéder à vos données, les rectifier, les effacer, en limiter le traitement ou les porter, vous opposer et retirer votre consentement à tout moment à contact@lukaoramas.com, et saisir l’autorité portugaise (CNPD). Chaque newsletter contient un lien de désinscription.")]),
  ]},
 "cookies": {
  "title": T("Cookie Policy", "Política de Cookies", "Política de Cookies", "Cookie policy", "Politique de cookies"),
  "intro": T("How cookies are used on lukaoramas.com.", "Cómo se usan las cookies en lukaoramas.com.", "Como são usados cookies em lukaoramas.com.", "Come vengono usati i cookie su lukaoramas.com.", "Comment les cookies sont utilisés sur lukaoramas.com."),
  "secs": [
   (T("Categories", "Categorías", "Categorias", "Categorie", "Catégories"),
    [T("•Essential: language and your cookie choice. Always on.", "•Esenciales: idioma y tu elección de cookies. Siempre activas.", "•Essenciais: idioma e a tua escolha de cookies. Sempre ativos.", "•Essenziali: lingua e la tua scelta sui cookie. Sempre attivi.", "•Essentiels : langue et votre choix de cookies. Toujours actifs."),
     T("•Analytics and embedded media (YouTube, Spotify): only after your consent.", "•Analítica y contenido incrustado (YouTube, Spotify): solo con tu consentimiento.", "•Estatística e conteúdo incorporado (YouTube, Spotify): só com o teu consentimento.", "•Analisi e contenuti incorporati (YouTube, Spotify): solo dopo il tuo consenso.", "•Mesure d’audience et contenus intégrés (YouTube, Spotify) : uniquement après votre accord.")]),
   (T("Your choice", "Tu elección", "A tua escolha", "La tua scelta", "Votre choix"),
    [T("Nothing optional loads before you choose. Change your choice at any time:", "No se carga nada opcional antes de que elijas. Cambia tu elección cuando quieras:", "Nada opcional é carregado antes de escolheres. Muda a tua escolha quando quiseres:", "Nulla di facoltativo si carica prima della tua scelta. Cambiala quando vuoi:", "Rien d’optionnel n’est chargé avant votre choix. Modifiez-le à tout moment :"), "{cookiebtn}"]),
  ]},
 "terms": {
  "title": T("Terms & Conditions", "Términos y Condiciones", "Termos e Condições", "Termini e Condizioni", "Conditions générales"),
  "intro": T("Terms for using lukaoramas.com and for requests made through it.", "Términos de uso de lukaoramas.com y de las solicitudes hechas a través de ella.", "Termos de uso de lukaoramas.com e dos pedidos feitos através dele.", "Termini di utilizzo di lukaoramas.com e delle richieste inviate tramite il sito.", "Conditions d’utilisation de lukaoramas.com et des demandes effectuées via le site."),
  "secs": [
   (T("Operator", "Operador", "Operador", "Gestore", "Exploitant"), [T("Luka Oramas — Independent Professional · NIF 273653318 · Porto, Portugal · contact@lukaoramas.com.", "Luka Oramas — Profesional independiente · NIF 273653318 · Oporto, Portugal · contact@lukaoramas.com.", "Luka Oramas — Trabalhador Independente · NIF 273653318 · Porto, Portugal · contact@lukaoramas.com.", "Luka Oramas — Professionista indipendente · NIF 273653318 · Porto, Portogallo · contact@lukaoramas.com.", "Luka Oramas — Professionnel indépendant · NIF 273653318 · Porto, Portugal · contact@lukaoramas.com.")]),
   (T("Requests", "Solicitudes", "Pedidos", "Richieste", "Demandes"), [T("Sending a form creates no contract. Bookings and collaborations are confirmed only in writing.", "Enviar un formulario no crea ningún contrato. Booking y colaboraciones solo se confirman por escrito.", "Enviar um formulário não cria qualquer contrato. Booking e colaborações só ficam confirmados por escrito.", "L’invio di un modulo non crea alcun contratto. Booking e collaborazioni sono confermati solo per iscritto.", "L’envoi d’un formulaire ne crée aucun contrat. Booking et collaborations sont confirmés uniquement par écrit.")]),
   (T("Store", "Tienda", "Loja", "Store", "Boutique"), [T("The store takes order requests only; nothing is charged on the site. Price, shipping and payment are confirmed by email before any purchase. Consumers keep their legal rights, including the 14-day withdrawal right for distance sales.", "La tienda solo recibe pedidos; en la web no se cobra nada. Precio, envío y pago se confirman por email antes de cualquier compra. Los consumidores mantienen sus derechos legales, incluido el desistimiento de 14 días en ventas a distancia.", "A loja recebe apenas pedidos; no site não é cobrado nada. Preço, envio e pagamento são confirmados por email antes de qualquer compra. Os consumidores mantêm os seus direitos legais, incluindo o direito de livre resolução de 14 dias nas vendas à distância.", "Lo store riceve solo richieste d’ordine; sul sito non si paga nulla. Prezzo, spedizione e pagamento sono confermati via email prima di ogni acquisto. I consumatori conservano i loro diritti, incluso il recesso di 14 giorni per le vendite a distanza.", "La boutique reçoit uniquement des demandes ; rien n’est facturé sur le site. Prix, livraison et paiement sont confirmés par email avant tout achat. Les consommateurs conservent leurs droits légaux, dont le droit de rétractation de 14 jours pour la vente à distance.")]),
   (T("Intellectual property", "Propiedad intelectual", "Propriedade intelectual", "Proprietà intellettuale", "Propriété intellectuelle"), [T("Music, images, texts and design on this site are protected. Covers belong to their respective artists and labels. No reproduction without written permission.", "La música, imágenes, textos y diseño de esta web están protegidos. Las portadas pertenecen a sus artistas y sellos. Prohibida la reproducción sin permiso escrito.", "A música, imagens, textos e design deste site estão protegidos. As capas pertencem aos respetivos artistas e editoras. Proibida a reprodução sem autorização escrita.", "Musica, immagini, testi e design di questo sito sono protetti. Le copertine appartengono ai rispettivi artisti ed etichette. Vietata la riproduzione senza permesso scritto.", "La musique, les images, les textes et le design de ce site sont protégés. Les pochettes appartiennent à leurs artistes et labels. Aucune reproduction sans autorisation écrite.")]),
   (T("Applicable law", "Ley aplicable", "Lei aplicável", "Legge applicabile", "Droit applicable"), [T("Portuguese law applies. Consumers may use the Livro de Reclamações Eletrónico.", "Se aplica la ley portuguesa. Los consumidores pueden usar el Livro de Reclamações Eletrónico.", "Aplica-se a lei portuguesa. Os consumidores podem usar o Livro de Reclamações Eletrónico.", "Si applica la legge portoghese. I consumatori possono usare il Livro de Reclamações Eletrónico.", "Le droit portugais s’applique. Les consommateurs peuvent utiliser le Livro de Reclamações Eletrónico."), "{livro}"]),
  ]},
 "legal": {
  "title": T("Legal notice", "Aviso legal", "Aviso legal", "Note legali", "Mentions légales"),
  "intro": T("Information about the operator of lukaoramas.com.", "Información sobre el operador de lukaoramas.com.", "Informação sobre o operador de lukaoramas.com.", "Informazioni sul gestore di lukaoramas.com.", "Informations sur l’exploitant de lukaoramas.com."),
  "secs": [
   (T("Operator", "Operador", "Operador", "Gestore", "Exploitant"), [T("Luka Oramas, Independent Professional. NIF 273653318. Porto, Portugal.", "Luka Oramas, profesional independiente. NIF 273653318. Oporto, Portugal.", "Luka Oramas, Trabalhador Independente. NIF 273653318. Porto, Portugal.", "Luka Oramas, professionista indipendente. NIF 273653318. Porto, Portogallo.", "Luka Oramas, professionnel indépendant. NIF 273653318. Porto, Portugal.")]),
   (T("Contact", "Contacto", "Contacto", "Contatti", "Contact"), ["contact@lukaoramas.com"]),
   (T("Domain", "Dominio", "Domínio", "Dominio", "Domaine"), ["lukaoramas.com"]),
   (T("Complaints", "Reclamaciones", "Reclamações", "Reclami", "Réclamations"), ["{livro}"]),
  ]},
}
