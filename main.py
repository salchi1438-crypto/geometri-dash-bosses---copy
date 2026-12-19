def on_overlap_tile(sprite, location):
    game.game_over(False)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile1
        """),
    on_overlap_tile)

def on_a_pressed():
    if pepe.is_hitting_tile(CollisionDirection.BOTTOM):
        pepe.vy = 0 - Math.sqrt(1.5 * (gravedad * salchi))
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_overlap_tile2(sprite2, location2):
    pepe.say_text("NIVEL 3 TE QUEDAN 0 NIVELES PARA LOS BOSSES FINALES",
        5000,
        True)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        miMosaico3
        """),
    on_overlap_tile2)

def on_overlap_tile3(sprite3, location3):
    game.game_over(False)
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.hazard_lava1,
    on_overlap_tile3)

def on_overlap_tile4(sprite4, location4):
    game.game_over(False)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile2
        """),
    on_overlap_tile4)

def on_overlap_tile5(sprite5, location5):
    pepe.say_text("NIVEL 2 TE QUEDA 1 NIVELES PARA LOS BOSSES FINALES",
        5000,
        True)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        miMosaico0
        """),
    on_overlap_tile5)

def on_overlap_tile6(sprite6, location6):
    pepe.say_text("NIVEL 1 TE QUEDAN 2 NIVELES PARA LOS BOSSES FINALES",
        5000,
        True)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        miMosaico
        """),
    on_overlap_tile6)

def enemigos2(columna: number, fila: number, belocidad: number):
    global boss, enemigos
    boss = sprites.create(img("""
            ...................
            ...................
            ...................
            .......fffff.......
            ......fdddddf......
            ......fddddff......
            .....fffddfdff.....
            ...ff6fddffdf6ff...
            ..f666fdddddf666f..
            .f66666fffff66666f.
            .f6666f6666666666f.
            f666666f6666666666f
            f666666f6666666666f
            f6666666f666666666f
            f66666666f66666666f
            f666666666f6666666f
            f666666666f6666666f
            f6666666666f666666f
            f66666666666f66666f
            f66666666666f66666f
            """),
        SpriteKind.enemy)
    tiles.place_on_tile(boss, tiles.get_tile_location(columna, fila))
    boss.set_bounce_on_wall(True)
    boss.set_velocity(belocidad, 0)
    enemigos += 1

def on_overlap_tile7(sprite7, location7):
    pepe.say_text("PARA MATAR A LOS BOSSES PISALES LA CABEZA", 5000, True)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        miMosaico5
        """),
    on_overlap_tile7)

def on_on_overlap(sprite8, otherSprite):
    global enemigos
    if sprite8.vy > 10:
        sprites.destroy(otherSprite, effects.trail, 500)
        enemigos += -1
        if enemigos == 0:
            game.game_over(True)
    else:
        info.change_life_by(-1)
        scene.camera_shake(4, 500)
        pause(1000)
sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap)

enemigos = 0
boss: Sprite = None
salchi = 0
gravedad = 0
pepe: Sprite = None
tiles.set_current_tilemap(tilemap("""
    nivel1
    """))
info.set_life(3)
pepe = sprites.create(img("""
        4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
        4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 4
        4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 4
        4 5 5 f f f f 5 5 f f f f 5 5 4
        4 5 5 f 1 1 f 5 5 f 1 f f 5 5 4
        4 5 5 f f 1 f 5 5 f 1 1 f 5 5 4
        4 5 5 f f f f 5 5 f f f f 5 5 4
        4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 4
        4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 4
        4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 4
        4 5 5 f f f f f f f f f f f 5 4
        4 5 5 5 5 5 5 5 5 f 2 f 2 f 5 4
        4 5 5 5 5 5 5 5 5 f 2 2 2 f 5 4
        4 5 5 5 5 5 5 5 5 5 f f f 5 5 4
        4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 4
        4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
        """),
    SpriteKind.player)
tiles.place_on_tile(pepe, tiles.get_tile_location(2, 7))
controller.move_sprite(pepe, 100, 0)
scene.camera_follow_sprite(pepe)
gravedad = 500
salchi = 33
pepe.ay = gravedad
enemigos2(23, 36, 40)
enemigos2(21, 36, 40)
enemigos2(19, 36, 40)
enemigos2(17, 36, 40)
enemigos2(15, 36, 40)
enemigos2(13, 36, 40)
enemigos2(11, 36, 40)
enemigos2(9, 36, 40)
enemigos2(7, 36, 40)
enemigos2(5, 36, 40)

def on_forever():
    music.play(music.string_playable("C5 B A B D G E F ", 130),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("D E D E D E D E ", 130),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("G A D A F G E F ", 130),
        music.PlaybackMode.UNTIL_DONE)
forever(on_forever)
