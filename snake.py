
# =============================================================
# 🐍 SNAKE - Ett spel byggt av oss tillsammans! 🐍
# =============================================================
# Det här är ett Snake-spel skrivet i Python.
# Vi bygger det steg för steg så att det är lätt att förstå.
# =============================================================

# ----- Steg 1: Importera och öppna ett fönster -----
# "import" betyder att vi hämtar verktyg som andra har gjort åt oss.
# "pygame" är ett verktyg för att göra spel.
# "random" hjälper oss att slumpa saker, som var maten hamnar.

import pygame
import random

# Här startar vi pygame så att det är redo att användas
pygame.init()

# ----- Storlek på fönstret -----
# Vi bestämmer hur stort fönstret ska vara (i pixlar).
# Tänk på pixlar som små prickar på skärmen.
BREDD = 600
HOJD = 400

# ----- Storlek på varje ruta -----
# Ormen och maten är uppbyggda av små rutor.
# Varje ruta är 20x20 pixlar stor.
RUTA = 20

# ----- Färger -----
# Färger skrivs som tre siffror: (Röd, Grön, Blå)
# Varje siffra kan vara 0 till 255.
# 0 betyder ingen färg, 255 betyder max färg.
SVART = (0, 0, 0)
VIT = (255, 255, 255)
GRON = (0, 200, 0)
ROD = (255, 0, 0)
MORKGRON = (0, 150, 0)

# ----- Hastighet -----
# Hur snabbt spelet går. Högre tal = snabbare.
# 8 är lagom för nybörjare!
HASTIGHET = 8

# ----- Skapa fönstret -----
# Vi skapar ett fönster med den bredd och höjd vi bestämde
fonster = pygame.display.set_mode((BREDD, HOJD))

# Vi ger fönstret en titel som syns högst upp
pygame.display.set_caption("🐍 Snake - Vårt spel!")

# ----- Klockan -----
# Klockan hjälper oss att styra hur snabbt spelet går
klocka = pygame.time.Clock()

# ----- Typsnitt för text -----
# Vi väljer hur texten i spelet ska se ut
typsnitt = pygame.font.SysFont("arial", 28)
litet_typsnitt = pygame.font.SysFont("arial", 20)


# =============================================================
# FUNKTIONER - Små bitar av kod som gör en sak var
# =============================================================

# ----- Funktion: Visa poäng på skärmen -----
# Den här funktionen skriver ut poängen i hörnet av skärmen
def visa_poang(poang):
    text = typsnitt.render("Poäng: " + str(poang), True, VIT)
    fonster.blit(text, (10, 10))


# ----- Funktion: Rita ormen -----
# Den här funktionen ritar alla delar av ormen som gröna rutor
def rita_orm(orm_kropp):
    for i, del_av_orm in enumerate(orm_kropp):
        x = del_av_orm[0]
        y = del_av_orm[1]
        # Huvudet (sista i listan) är ljusare grönt
        if i == len(orm_kropp) - 1:
            pygame.draw.rect(fonster, GRON, (x, y, RUTA, RUTA))
        else:
            pygame.draw.rect(fonster, MORKGRON, (x, y, RUTA, RUTA))


# ----- Funktion: Visa "Game Over"-skärmen -----
# Den här funktionen visas när man förlorar
def visa_game_over(poang):
    # Fyll hela skärmen med svart
    fonster.fill(SVART)

    # Skriv "Game Over!" i mitten
    game_over_text = typsnitt.render("Game Over!", True, ROD)
    text_bredd = game_over_text.get_width()
    fonster.blit(game_over_text, (BREDD // 2 - text_bredd // 2, HOJD // 2 - 60))

    # Visa slutpoängen
    poang_text = typsnitt.render("Poäng: " + str(poang), True, VIT)
    text_bredd = poang_text.get_width()
    fonster.blit(poang_text, (BREDD // 2 - text_bredd // 2, HOJD // 2 - 10))

    # Instruktion för att starta om
    omstart_text = litet_typsnitt.render("Tryck MELLANSLAG för att spela igen", True, VIT)
    text_bredd = omstart_text.get_width()
    fonster.blit(omstart_text, (BREDD // 2 - text_bredd // 2, HOJD // 2 + 40))

    avsluta_text = litet_typsnitt.render("Tryck ESC för att avsluta", True, VIT)
    text_bredd = avsluta_text.get_width()
    fonster.blit(avsluta_text, (BREDD // 2 - text_bredd // 2, HOJD // 2 + 70))

    # Uppdatera skärmen så att texten syns
    pygame.display.update()


# ----- Funktion: Skapa ny mat -----
# Maten hamnar på en slumpmässig plats i fönstret
def skapa_mat(orm_kropp):
    while True:
        # Slumpa en position som passar i rutnätet
        mat_x = random.randrange(0, BREDD, RUTA)
        mat_y = random.randrange(0, HOJD, RUTA)
        # Se till att maten inte hamnar på ormen
        if [mat_x, mat_y] not in orm_kropp:
            return [mat_x, mat_y]


# =============================================================
# HUVUDSPELET - Här händer allt!
# =============================================================

def spela():
    # ----- Steg 2: Skapa ormen -----
    # Ormen är en lista av positioner [x, y].
    # Varje position är en ruta på skärmen.
    # Ormen börjar i mitten av skärmen med 3 delar.
    start_x = BREDD // 2
    start_y = HOJD // 2
    orm_kropp = [
        [start_x - 2 * RUTA, start_y],  # Svansen
        [start_x - RUTA, start_y],       # Mitten
        [start_x, start_y],              # Huvudet
    ]

    # ----- Steg 3: Ormens rörelse -----
    # Ormen rör sig åt ett håll i taget.
    # Vi sparar riktningen som x-förändring och y-förändring.
    riktning_x = RUTA  # Börjar med att gå åt höger
    riktning_y = 0

    # ----- Steg 4: Skapa mat -----
    # Maten är en röd ruta som ormen ska äta
    mat = skapa_mat(orm_kropp)

    # ----- Steg 5: Poängräkning -----
    poang = 0

    # ----- Spelloop -----
    # Det här är hjärtat av spelet!
    # Loopen körs om och om igen, ungefär 8 gånger per sekund.
    # Varje gång: läs knappar → flytta orm → kolla krockar → rita allt
    spelet_ar_igang = True

    while spelet_ar_igang:

        # --- Läs knapptryckningar ---
        # Vi kollar om spelaren har tryckt på någon knapp
        for handelse in pygame.event.get():

            # Om man stänger fönstret, avsluta
            if handelse.type == pygame.QUIT:
                pygame.quit()
                return False  # False = avsluta helt

            # Om man trycker på en tangent
            if handelse.type == pygame.KEYDOWN:

                # Pil upp = rör dig uppåt (men inte om vi redan går nedåt)
                if handelse.key == pygame.K_UP and riktning_y != RUTA:
                    riktning_x = 0
                    riktning_y = -RUTA

                # Pil ner = rör dig nedåt (men inte om vi redan går uppåt)
                elif handelse.key == pygame.K_DOWN and riktning_y != -RUTA:
                    riktning_x = 0
                    riktning_y = RUTA

                # Pil vänster = rör dig åt vänster (men inte om vi redan går höger)
                elif handelse.key == pygame.K_LEFT and riktning_x != RUTA:
                    riktning_x = -RUTA
                    riktning_y = 0

                # Pil höger = rör dig åt höger (men inte om vi redan går vänster)
                elif handelse.key == pygame.K_RIGHT and riktning_x != -RUTA:
                    riktning_x = RUTA
                    riktning_y = 0

        # --- Flytta ormen ---
        # Vi räknar ut var huvudet hamnar härnäst
        huvud_x = orm_kropp[-1][0] + riktning_x
        huvud_y = orm_kropp[-1][1] + riktning_y
        nytt_huvud = [huvud_x, huvud_y]

        # ----- Steg 6: Kolla om ormen krockar -----

        # Krockar med väggen?
        if huvud_x < 0 or huvud_x >= BREDD or huvud_y < 0 or huvud_y >= HOJD:
            spelet_ar_igang = False
            break

        # Krockar med sig själv?
        if nytt_huvud in orm_kropp:
            spelet_ar_igang = False
            break

        # Lägg till det nya huvudet framåt
        orm_kropp.append(nytt_huvud)

        # --- Kolla om ormen äter maten ---
        if huvud_x == mat[0] and huvud_y == mat[1]:
            # Ormen åt maten! Vi får poäng!
            poang = poang + 1
            # Skapa ny mat på en ny plats
            mat = skapa_mat(orm_kropp)
            # Vi tar INTE bort svansen, så ormen växer!
        else:
            # Ormen åt ingen mat, ta bort svansen så ormen behåller sin längd
            orm_kropp.pop(0)

        # --- Rita allt på skärmen ---
        # Fyll hela skärmen med svart (sudda det gamla)
        fonster.fill(SVART)

        # Rita maten som en röd ruta
        pygame.draw.rect(fonster, ROD, (mat[0], mat[1], RUTA, RUTA))

        # Rita ormen
        rita_orm(orm_kropp)

        # Visa poängen
        visa_poang(poang)

        # Uppdatera skärmen så att allt syns
        pygame.display.update()

        # Vänta lite så att spelet inte går för snabbt
        klocka.tick(HASTIGHET)

    # ----- Steg 7: Game Over och omstart -----
    # Spelet är slut! Visa Game Over-skärmen
    visa_game_over(poang)

    # Vänta tills spelaren bestämmer sig
    while True:
        for handelse in pygame.event.get():
            if handelse.type == pygame.QUIT:
                pygame.quit()
                return False  # Avsluta helt

            if handelse.type == pygame.KEYDOWN:
                if handelse.key == pygame.K_SPACE:
                    return True   # True = spela igen!
                if handelse.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return False  # Avsluta


# =============================================================
# STARTA SPELET
# =============================================================
# Vi kör spelet i en loop. Om spelaren vill spela igen
# så körs spela() en gång till. Annars stängs allt av.

spela_igen = True
while spela_igen:
    spela_igen = spela()
