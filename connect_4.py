"""
Connecta 4 — Plantilla per al Laboratori 2 (Introducció a la Programació)

Entrega:
- Un únic fitxer Python: PNNN_TNN_P3_U1_U2.py
- Ha d'executar-se localment amb: `python PNNN_TNN_P2_U1_U2.py`

Restriccions / Regles d'estil:
- Requereix pygame (instal·la amb `pip install pygame` si encara no el tens)
- Sí a `list`, `tuple`. No a `class`, no a `dict` ni cap estructura que no hàgim vist a classe
- Aquesta vegada no donem la signatura de cap funció. Tu decideixes l'estructura del programa!
- Totes les funcions han de rebre la informació necessària com a paràmetres, sense variables globals!
- Per aquest motiu, potser caldrà definir alguna variable dins de la funció main(), abans d'iniciar el bucle principal
- La part de renderitzat és totalment funcional i es proporciona al bucle principal; no cal canviar-la
- Però caldrà que hi afegeixis tota la lògica del joc

Control anti-IA de copiar/enganxar:
- Has de ser capaç d'explicar al professor tot el teu codi
- Has de ser capaç d'explicar seccions específiques del programa per verificar-ne la comprensió

Quin codi es proporciona:
Una vista simple però totalment funcional en pygame perquè l'alumnat es pugui centrar en el model i la lògica del joc.
La part de pygame (vista):
- dibuixa el tauler buit
- converteix els clics del ratolí a la franja superior en un índex de columna per detectar la columna de l'usuari
- dibuixa una fitxa en una posició (col,row) quan se li demana
Tota la lògica l'has d'implementar tu

Què heu d'implementar:
Dins de main():
- abans d'entrar al bucle principal i abans d'inicialitzar pygame, crida get_config() i pregunta a l'usuari si vol modificar condicions
- dins del bucle principal, has d'implementar tota la lògica del joc
- FES-HO TOT D'UNA MANERA BEN ESTRUCTURADA
- DEFINEIX I TRUCA TANTES FUNCIONS COM CONSIDERIS CONVENIENT

Fora de main:
defineix totes les funcions que es cridin:
- per a la configuració (get_config() i el que es cridi des d'aquí)
- per gestionar tota la lògica del joc
"""

import sys
import pygame
from random import randint

# =========================
# Configuració de tauler i UI
# =========================

# no cal canviar cap constant aquí — fes-ho sota la teva responsabilitat
# si canvies alguna d'aquestes opcions a get_config(), crea una nova variable — no sobreescriguis cap constant
COLS = 7
ROWS = 6
CELL_SIZE = 100            # píxels per cel·la
GRID_LINE = 6              # gruix de les línies de la graella del tauler
PADDING = 40               # marge exterior al voltant del tauler
TOKEN_MARGIN = 10          # marge interior dins d'una cel·la per al radi de la fitxa
SELECT_STRIP_HEIGHT = 60   # franja clicable sobre el tauler per seleccionar columna

WIDTH = PADDING * 2 + COLS * CELL_SIZE
HEIGHT = PADDING * 2 + ROWS * CELL_SIZE + SELECT_STRIP_HEIGHT

# Alguns colors predefinits (RGB)
# Pots crear els teus propis colors si vols (fes-ho des de get_config())
BG = (20, 24, 28)
BOARD_BG = (35, 60, 120)
GRID_COLOR = (15, 35, 85)
EMPTY_COLOR = (12, 16, 22)
RED = (220, 50, 47)
YELLOW = (253, 216, 53)
WHITE = (240, 240, 240)

# =========================
# Geometria (només vista)
# =========================
# millor no tocar res
BOARD_LEFT = PADDING
BOARD_TOP = PADDING + SELECT_STRIP_HEIGHT
BOARD_WIDTH = COLS * CELL_SIZE
BOARD_HEIGHT = ROWS * CELL_SIZE

# =========================
# Globals (només vista)
# =========================
screen = None   # per a pygame

# =========================
# Escriviu aquí les vostres funcions !!!!!!!!

def crear_taulell(rows : int , cols : int) -> list[list[int]] : 
    """Crea matrius amb dos parametres qu l'usuari introdueix (nombre de files , nombre de columnes)"""
    taulell = []
    for i in range(rows) :
        fila = [0] * cols
        taulell.append(fila)
    return taulell

def escollir_jugador_inicial() -> int : 
    """Escolleix un nombre aleatori entre el 1 i el 2 per veure quin jugador té el torn inicial"""
    inici = randint( 1 , 2 )
    return inici

def columna_disponible(board : list[list[int]] , columna : int) -> bool : 
    """comprova si la columna introduïda té algún espai disponible"""
    #per veure que la columna estiugui en el rang comprovem que estigui dins dels limits de la longitud de les files
    if 0 <= columna < len(board[0]) : 
        #mirem la primera fila ja que si aquessta no es lliure les de sota tampoc
        if board[0][columna] == 0 : 
            return True
        else : 
            return False
    else : 
        return False

def minim_disponible(board :list[list[int]] , columna : int) -> int | None : 
   """busca la fila que té un espai disponible i es troba més inferior en la matriu respecte la columna introduïda"""
   disponible = None
   #truquem la funció anterior per provar la disponibilitat de la columna
   if columna_disponible(board , columna) == True : 
       for fila in range(len(board)) : 
          #per trobar la fila disponible fem un bucle amb una comparacio del valor que colem cambia amb 0
           if board[fila][columna] == 0: 
               disponible = fila
  #no fem cap else ja que si no es compleix la condició ja retorna none (d'aquesta manera indiquem que no hi ha disponibilitat a la columna)
       return disponible

def escollir_maquina_dumb(board : list[list[int]]) -> int : 
    """escolleix una columna aleatoria qualsevol de la matriu assegurant que estigui amb algún espai disponible"""
    columna_A = randint( 0 , len(board[0]) -1 )
     #fem el randint de 0 a len(board) - 1 per poder trobar columnes del 0 a 6 en aquest cas i no de 1 a 7
    while not columna_disponible(board , columna_A) : 
     #ens asegurem que la columna aleatoria estigui disponible
         columna_A = randint(0 , len(board[0]) - 1)   
    return columna_A

def qui_guanya(jugador, board):
    columnes = len(board[0])
    files = len(board)

    for f in range (files):
        for c in range (columnes - 3) : 
            if (board[f][c] == jugador 
                and board[f][c+1] == jugador
                and board[f][c+2] == jugador
                and board[f][c+3] == jugador) : 
                return True
#Comprovem si hi ha 4 fitxes en línia en horitzontal mirant si i ha 4 espais seguits que siguin del mateix jugador

    for f in range (files - 3):
        for c in range (columnes) : 
            if (board[f][c] == jugador 
                and board[f+1][c] == jugador
                and board[f+2][c] == jugador
                and board[f+3][c] == jugador) : 
                return True
#Comprovem si hi ha 4 fitxes en línia en vertical mirant si i ha 4 espais seguits que siguin del mateix jugador

    for f in range (files - 3):
        for c in range (columnes-3) : 
            if (board[f][c] == jugador 
                and board[f+1][c+1] == jugador
                and board[f+2][c+2] == jugador
                and board[f+3][c+3] == jugador) : 
                return True
#Comprovem si hi ha 4 fitxes en diagonal oberta mirant si i ha 4 espais seguits que siguin del mateix jugador
    for f in range (files, 3):
        for c in range (columnes-3) : 
            if (board[f][c] == jugador 
                and board[f-1][c+1] == jugador
                and board[f-2][c+2] == jugador
                and board[f-3][c+3] == jugador) : 
                return True
 #Comprovem si hi ha 4 fitxes en diagonal tancada mirant si i ha 4 espais seguits que siguin del mateix jugador           
    return False

def torn_maquina(board, jugador_maquina, color_maquina):
    col = escollir_maquina_dumb(board)
    #demanem a la funció que esculli una columna

    fila = minim_disponible(board, col)
    #demanem a la funció que trobi la fila en la que cau

    posar_fitxa(board, fila, col, color_maquina, jugador_maquina)
    #posem la fitxa

def posar_fitxa(board, fila, col, color, jugador):
    board[fila][col] = jugador
    place_piece(col, fila, color)
#Pintem la fitxa al pygame


def seguent_jugador(jugador) : 
    if jugador == 2 : 
        return 1
    elif jugador == 1 : 
        return 2
#Fem que si el jugador sigui el que no està jugant

def empat(board) : 
    for col in range(len(board[0])) : 
        if columna_disponible(board, col) == True : 
            return False
    return True
#Si hi ha alguna columna que encara quedi sense omplir
def ask_yes_no(prompt: str) -> bool:
    pregunta = input(f"{prompt}  (y/n) : ") 
    pregunta = pregunta.lower()     
    pregunta = pregunta.strip() 
    #transformem la variable pregunta per fer una comparació més curta  
    if pregunta == "yes" or pregunta == "y" :   
        return True 
    elif pregunta == "no" or pregunta == "n" :  
        return False    
    else:   
        #fem un bucle per si s'equivoca al premer les lletres i acaba amb   
        #uns nous condicionals perque la funció retorni valors
        while not(pregunta == "yes" or pregunta == "y" or pregunta == "no" or pregunta == "n"):
            pregunta = input("ERROR (y/n) : ")
            pregunta = pregunta.lower() 
            pregunta = pregunta.strip()
        if pregunta == "yes" or pregunta == "y" : 
            return True
        else: 
            return False

def read_int_in_range(prompt: str, low: int, high: int) -> int:
    i= 0
    #fem un bucle amb la variable i perque només se surti d'aquest en arribar al return
    while i == 0 : 
        try : 
            #com estem dins del while sempre demanarà el valor de num fins que compleixi el condicional
            num = int(input(prompt))
            if num >= low and num <= high : 
                return num
            else : 
                 print("ERROR VALOR FORA DE RANG")
        #el try-except és perque en cas d'equivocar-se en el input que no falli el programa
        except ValueError : 
            print("ERROR TECLA NO RECONEGUDA")

def read_color(prompt: str) -> tuple[int, int, int]:
    #aprofitem la funció que hem definit anteriorment
    #per detectar que els valors dels colors estiguin en rang
    r = read_int_in_range(f"{prompt} -Vermell(R) : "  , 0 , 255)
    g = read_int_in_range(f"{prompt} -Verd(G) : " , 0 , 255)
    b = read_int_in_range(f"{prompt} -Blau(B) : " , 0 , 255)
    return (r , g , b)
def get_config():

    #establim valors predeterminats a les variables perque en cas de no voler cambiar la configuració aquesta funció retorni valors
    jugador_1 = True 
    jugador_2 = False 
    colors_j1 = RED
    colors_j2 = YELLOW
    if ask_yes_no( "vol cambiar la configuració per defecte?") == True : 

        if ask_yes_no("vol jugar contra la màquina?") == True : 
        #la resposta només cambia el valr boleà del jugador 2 ja que almenys sempre ha de jugar un humà    
            jugador_2 = False
            colors_j1 = read_color("Colors del jugador 1 " )
            colors_j2 = read_color("Colors de la màquina " )
        #encara que els colors es podrien demanar dora d'aquest if els demanem així per personalitzar el missatge amb màquina o jugador 2
        else:
            jugador_2 = True
            colors_j1 = read_color("Colors del jugador 1 " )
            colors_j2 = read_color("Colors del jugador 2 " )
    
    return jugador_1 , jugador_2 , colors_j1 , colors_j2

# defineix aquí totes les funcions addicionals que calguin per a la configuració
# mantén-ho net, clar i ben estructurat

# ==============================================
# Part 2: Lògica del joc (es crida des del bucle principal)

# Defineix tantes funcions com consideris convenient
# per mantenir-ho net, clar i ben estructurat


def paint_piece_demo(col):
    """ Aquest codi només mostra com fer servir place_piece()
    place_piece() dibuixa una fitxa d'un color determinat en una posició donada (col i row)
    En aquesta demo només fem servir valors aleatoris (modifica-ho/elimina-ho!)"""
    
    rand_row = randint(0,ROWS-1) # fila aleatòria
    rand_color = (randint(0,255),randint(0,255),randint(0,255)) # color aleatori
    print(f"col:{col}, row:{rand_row}, color:{rand_color}")
    place_piece(col, rand_row, rand_color)



# ========================================
# Funcions d'ajuda per a la vista — No cal canviar res
# ========================================

def cell_center(col, row):
    """Retorna el centre en píxels (x, y) d'una cel·la donada."""
    x = BOARD_LEFT + col * CELL_SIZE + CELL_SIZE // 2
    y = BOARD_TOP + row * CELL_SIZE + CELL_SIZE // 2
    return x, y

def draw_board():
    """Dibuixa l'estructura del tauler (fons + franja de selecció + forats buits)."""
    # Fons
    screen.fill(BG)

    # Franja de selecció (part superior)
    sel_rect = pygame.Rect(PADDING, PADDING, BOARD_WIDTH, SELECT_STRIP_HEIGHT)
    pygame.draw.rect(screen, (50, 50, 55), sel_rect, border_radius=10)
    # Marques de columna a la franja
    for c in range(COLS):
        cx = BOARD_LEFT + c * CELL_SIZE + CELL_SIZE // 2
        cy = PADDING + SELECT_STRIP_HEIGHT // 2
        pygame.draw.circle(screen, WHITE, (cx, cy), 8)

    # Rectangle de fons del tauler
    board_rect = pygame.Rect(BOARD_LEFT, BOARD_TOP, BOARD_WIDTH, BOARD_HEIGHT)
    pygame.draw.rect(screen, BOARD_BG, board_rect, border_radius=16)

    # Forats de la graella (buits)
    token_radius = (CELL_SIZE // 2) - TOKEN_MARGIN
    for row in range(ROWS):
        for col in range(COLS):
            cx, cy = cell_center(col, row)
            pygame.draw.circle(screen, GRID_COLOR, (cx, cy), token_radius + GRID_LINE // 2)
            pygame.draw.circle(screen, EMPTY_COLOR, (cx, cy), token_radius)

    pygame.display.flip()

def place_piece(col:int, row:int, color:tuple) -> bool: 
    """ Dibuix només-vista: pinta una fitxa a (col,row) amb el color donat (R,G,B).
    Retorna True si (col,row) és dins dels límits i la dibuixa; False en cas contrari.

    Sense comprovacions d'ocupació, gravetat ni torns. El teu model decideix la validesa
    i després crida aquesta funció per reflectir el canvi visualment. """
    if screen is None:
        return False
    if not (0 <= col < COLS and 0 <= row < ROWS):
        return False

    cx, cy = cell_center(col, row)
    token_radius = (CELL_SIZE // 2) - TOKEN_MARGIN
    pygame.draw.circle(screen, color, (cx, cy), token_radius)
    pygame.draw.circle(screen, WHITE, (cx, cy), token_radius, width=2)
    pygame.display.flip()
    return True

def sel_column(mouse_pos):
    """Converteix una posició del ratolí en un índex de columna només dins de la franja superior de selecció.
    Retorna None si és fora. No hi ha lògica del joc aquí."""
    # comprova que el clic ha estat a la franja superior de selecció
    x, y = mouse_pos
    if not (PADDING <= x <= PADDING + BOARD_WIDTH and PADDING <= y <= PADDING + SELECT_STRIP_HEIGHT):
        return None
    
    # comprova la validesa de la columna
    col = (x - BOARD_LEFT) // CELL_SIZE
    if 0 <= col < COLS:
        return col
    else: 
        return None

def handle_mouse_click(mouse_pos):
    """Gestor mínim: només ens interessen els clics dins de la franja 
    i simplement cridem sel_col() per comprovar-ho"""
    return sel_column(mouse_pos)


# =========================
# Principal (basat en esdeveniments, espera bloquejant, sense FPS)
# =========================

def main():
    """PENDENT ALUMNES: Haureu d'afegir coses aquí, 
    per a la configuració d'usuari (abans del bucle principal)
    i per gestionar tota la lògica del joc (dins del bucle principal) """
    global screen

    # PENDENT: Defineix algunes variables abans d'iniciar pygame, com ara ...
    # board         # crea una matriu COLSxROWS plena de zeros
    # vs_machine    # booleà
    # ..... 
    # fes qualsevol configuració necessària, entrada d'usuari, etc.
    # pots preguntar opcions com colors, 2 o 1 jugadors, etc.
    board = crear_taulell(ROWS , COLS)

    jugador_1 , jugador_2 , colors_j1 ,  colors_j2 = get_config()
    vs_machine = not jugador_2
    torn = escollir_jugador_inicial()
    if torn == 1 : 
        print("COMENÇA EL JUGADOR 1")

    else : 

        if not vs_machine: 
            print("COMENÇA EL JUGADOR 2")

        else: 
            print("COMENÇA LA MÀQUINA")
            col = escollir_maquina_dumb(board)
            fila = minim_disponible(board, col)
            posar_fitxa(board, fila, col, colors_j2, 2) 
            torn = seguent_jugador(torn)



                
    # inici de pygame — No cal tocar res aquí
    pygame.init()
    pygame.display.set_caption("Connect 4 Basic")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    # Permetre només el conjunt mínim d'esdeveniments
    pygame.event.set_allowed([pygame.QUIT, pygame.MOUSEBUTTONDOWN])
    draw_board() # el tauler es dibuixa a l'inici

    running = True
    game_over = False
    while running:
        event = pygame.event.wait()  # espera bloquejant fins que arribi un esdeveniment
        # només considerem 2 esdeveniments: QUIT (tancar la finestra) i 
        # MOUSEBUTTONDOWN a la part superior de la finestra, per triar una columna
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not game_over:
            col = handle_mouse_click(event.pos) # retorna el número de columna o None
            #commprovem que el clic sigui en espai i columna vàlid
            if col is not None and columna_disponible(board, col):
                #torn del jugador humà
                fila = minim_disponible(board , col)
                if torn == 1 : 
                    color_actual = colors_j1 
                else : 
                    color_actual = colors_j2
                posar_fitxa(board, fila, col, color_actual, torn)

                if qui_guanya(torn , board) : 
                    print(f"GUANYA EL JUGADOR {torn}")
                    game_over = True
                elif empat(board) : 
                    print("EMPAT NO QUEDA ESPAI AL TAULELL")
                    game_over = True
                else : 
                    torn = seguent_jugador(torn)

                if vs_machine and not game_over and torn == 2: 
                    torn_maquina(board , 2 , colors_j2)

                    if qui_guanya(2, board): 
                        print("HA GUANYAT LA MÀQUINA")
                        game_over = True
                    elif empat(board) : 
                        print("EMPAT NO QUEDA ESPAI AL TAULELL")
                        game_over = True
                    else : 
                        torn = seguent_jugador(torn)

    pygame.quit()
    sys.exit(0)

if __name__ == "__main__":
    main()