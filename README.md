Informe Pràctica 3 d’Introducció a la Programació
1. Equip i repartiment de tasques. :  (a few lines) 
Hem acordat i fet el repartiment de les tasques d’aquesta pràctica de la següent manera: 
En Miguel (U282280) ha fet : 
funció que actualitza el taulell
funció de comprovació de victòria
funció per comprovar si hi ha empat
funció per alternar torns
estructura del main
En Víctor (U281525) ha fet : 
get_cofig()
funció per sorteig de torn inicial
funció per crear la matriu representativa del taulell
funció per buscar columnes disponibles
funció per crear els moviments de la màquina versió “menys intel·ligent”
funció “més intel·ligent dels moviments de la màquina”
2. Visió general del disseny i flux de dades sense globals. (~half a page) 
El programa, funciona dividit principalment per 2 blocs principals, les funcions que hem fet que són tota la part lògica que modifica la matriu i la part que dibuixa en el taulell i gestiona el tema del pygame.
Aquestes funcionalitats es junten en entrar en el main on primer es demana la configuració, després es fa el sorteig per veure qui inicia el joc. Després entra en el bucle principal on espera els clicks de l'usuari i s’apliquen les funcions definides de lògica.
A més durant el bucle principal del main aquesta funciona completament amb variables locals sense afectar a les variables generals. 
3. Decisions clau d'implementació. 
3.1 Representació del taulell i gestió de columnes: 
Per fer la representació del taulell hem creat la funció crear_taulell(), en la qual s’introdueixen un nombre de files i un nombre de columnes. Mitjançant iteracions amb un bucle for en base al nombre de files introduït, afegim a una llista buida una llista de 0 amb el nombre de columnes introduït per cada iteració; d’aquesta manera queda més general que formar una matriu directa de 6 x 7. 
Per altra banda, per trobar l’espai més inferior disponible en la columna hem definit la funció minim_disponible(), que mitjançant iteracions amb un bucle for va actualitzant la variable disponible; aquesta s’actualitza amb l'índex que té un 0 en la columna seleccionada i, d’aquesta manera, en acabar les iteracions tindrà el valor més baix de fila disponible. Si no en troba cap, la funció retornarà None. A més, per veure la disponibilitat de la columna hem creat la funció columna_disponible(); aquesta mira si en la primera fila hi ha un 0, ja que com hem definit en la funció anterior, si en la primera fila aquesta columna no té un 0, no pot tenir cap altre 0. Aquesta funció ha estat formada principalment per estructures de condicionals i retorna un booleà. 
3.2 Detecció del 4 en ratlla:
Per detectar el 4 en ratlla s’ha plantejat la funció qui_guanya(jugador,board), on s’han fet les comprovacions per a les 4 diferents sitiuacions on podem trobar un 4 en ratlla. En totes s’ha fet un doble bucle for que recorre les files i le columnes de la matriu board i comprova si la casella inicial i les 3 següents (en les direccions corresponents) tenen el número del jugador actual. En totes s’ha utilitzat el range() per evitar que surtin del taulell.
Per als 4 en ratlla en horitzontal s’ha recorregut totes les files, però les columnes només fins a columnes - 3,  comprovant c, c+1, c+2 i c+3 per no sortir per la dreta.

Per als 4 en ratlla en vertical s’ha recorregut les files fins a files-3 i totes les columnes, comprovant f, f+1. f+2 i f+3 (igual que en l’anterior però mantenint la columna constant i canviant les files.

Per als 4 en ratlla en diagonal oberta s’ha anat baixant una fila i avançant una columna a la dreta a cada pas (f+1, c+1, etc.), parant a files - 3 i a columnes - 3 per no sortir-nos del taulell.

Per als 4 en ratlla en diagonal tancada s’ha anat pujant una fila i avançant una columna a la dreta a cada pas (f-1, c+1) aturant-se a columnes - 3 per no sortir per la dreta.

3.3 Moviments de la màquina:
Per fer la versió “menys intel·ligent” de la màquina hem aprofitat la funció randint importada de la llibreria random per fer que esculli una columna aleatòria. Per verificar que la columna escollida estigui disponible, hem fet un bucle while not columna_disponible() i, sempre que es compleixi aquesta condició, es torna a generar un nombre aleatori fins que sigui una columna disponible. 
3.4 Validació dels inputs del usuari al get_config i en escollir columnes:
Per validar els inputs que dona l’usuari en el menú de configuració hem reutilitzat les funcions de la pràctica anterior (ask_yes_no(), read_int_in_range() i read_color()), i hem tingut en compte l'avaluació del professorat per millorar alguna d’aquestes funcions. 

Per altra banda, per validar que les columnes escollides són correctes, en la plantilla se’ns proporciona una funció que s’anomena handle_mouse_click(). 

4. Problemes trobats i com s'han resolt. (~half a page) 
En un inici per crear escolleix_maquina_dumb() (la versió menys intel·ligent de la màquina), va haver una confusió respecte al nombre de columnes on es va fer un len(board) cosa que comptava les files i no les columnes, a més sense comptar la fila 0. Es va solucionar de la següent manera, posant l'índex de la primera fila [0] en el len, és a dir posant: len(board[0]). per comptar les columnes que tenía la primera dila per tant la matriu hauria de tenir les mateixes i restant 1 per que comenci del 0.

També s’han trobat complicacions a l’hora de plantejar la funció qui_guanya(jugador, board), ja que tot i no trobar dificultats en el plantejament de la comprobació vertical i horitzontal, el plantejament de les diagonals ha necessitat més temps per pensar-ho. A part, ens hem trobat amb el problema de que es sortia del taulell, per això hem utilitzat el range (per exemple, fins a columnes-3.
5. Proves realitzades i funcionalitats opcionals. (a few lines) 
Per provar moltes de les funcions, s’ha fet servir el colab usant prints per veure que realment feien les nostres funcions respecte la matriu.
6. Ús d'eines d'IA 
L’ús de la Intel·ligència artificial ha sigut molt limitat, sent aquesta utilitzada només a l’hora de preguntar dubtes molt puntuals de comprensió del codi, per preguntar dubtes sobre el funcionament de GitHub, traducció parcial d’enunciats per millorar la comprensió dels  requeriments de la funció abans de fer-la i per detectar tant faltes d'ortografia en el codi com en el informe.
