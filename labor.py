import pygame
import sys


def kaivita_labor(ekraan, kell):
    laius, korgus = ekraan.get_size()
    pygame.display.set_caption("Katkine AI")

    font = pygame.font.SysFont("arial", 22)
    pealkiri_font = pygame.font.SysFont("arial", 32, bold=True)

    lore_read = [
        "Kunagi tegeles kinnine labor eksperimentidega,",
        "kus loodi iseseisev tehisintellekt.",
        "",
        "Süsteem lukustas kompleksi ja elekter kadus.",
        "Nüüd on vana arvuti uuesti käivitunud",
        "ja saadab pimedusse ohtlikke olendeid.",
        "",
        "Sinu ainus relv on taskulamp.",
        "Kogu olendid purki, teeni raha",
        "ja hävita lõpuks vana AI-server.",
        "",
        "Vajuta ENTER, et siseneda laborisse..."
    ]

    olek = "lore"

    while True:
        for sundmus in pygame.event.get():
            if sundmus.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if sundmus.type == pygame.KEYDOWN:
                if olek == "lore" and sundmus.key == pygame.K_RETURN:
                    olek = "mang"

        ekraan.fill((0, 0, 0))

        if olek == "lore":
            pealkiri = pealkiri_font.render("Katkine AI", True, (220, 50, 50))
            ekraan.blit(pealkiri, (50, 40))

            y = 100
            for rida in lore_read:
                if rida == "Vajuta ENTER, et siseneda laborisse...":
                    tekst = font.render(rida, True, (255, 220, 80))
                else:
                    tekst = font.render(rida, True, (220, 220, 220))
                ekraan.blit(tekst, (50, y))
                y += 32

        elif olek == "mang":
            info = font.render("Oled nüüd pimedas laboris...", True, (150, 150, 150))
            ekraan.blit(
                info,
                (laius // 2 - info.get_width() // 2, korgus // 2 - info.get_height() // 2)
            )

        pygame.display.flip()
        kell.tick(60)


if __name__ == "__main__":
    pygame.init()
    pohiekraan = pygame.display.set_mode((900, 600))
    pohikell = pygame.time.Clock()
    kaivita_labor(pohiekraan, pohikell)