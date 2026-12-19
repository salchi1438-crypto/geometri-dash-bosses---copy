scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile1`, function (sprite, location) {
    game.gameOver(false)
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (pepe.isHittingTile(CollisionDirection.Bottom)) {
        pepe.vy = 0 - Math.sqrt(1.5 * (gravedad * salchi))
    }
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`miMosaico3`, function (sprite, location) {
    pepe.sayText("NIVEL 3 TE QUEDAN 0 NIVELES PARA LOS BOSSES FINALES", 5000, true)
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.hazardLava1, function (sprite, location) {
    game.gameOver(false)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile2`, function (sprite, location) {
    game.gameOver(false)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`miMosaico0`, function (sprite, location) {
    pepe.sayText("NIVEL 2 TE QUEDA 1 NIVELES PARA LOS BOSSES FINALES", 5000, true)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`miMosaico`, function (sprite, location) {
    pepe.sayText("NIVEL 1 TE QUEDAN 2 NIVELES PARA LOS BOSSES FINALES", 5000, true)
})
function enemigos2 (columna: number, fila: number, belocidad: number) {
    boss = sprites.create(img`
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
        `, SpriteKind.Enemy)
    tiles.placeOnTile(boss, tiles.getTileLocation(columna, fila))
    boss.setBounceOnWall(true)
    boss.setVelocity(belocidad, 0)
    enemigos += 1
}
scene.onOverlapTile(SpriteKind.Player, assets.tile`miMosaico5`, function (sprite, location) {
    pepe.sayText("PARA MATAR A LOS BOSSES PISALES LA CABEZA", 5000, true)
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Enemy, function (sprite, otherSprite) {
    if (sprite.vy > 10) {
        sprites.destroy(otherSprite, effects.trail, 500)
        enemigos += -1
        if (enemigos == 0) {
            game.gameOver(true)
        }
    } else {
        info.changeLifeBy(-1)
        scene.cameraShake(4, 500)
        pause(1000)
    }
})
let enemigos = 0
let boss: Sprite = null
let salchi = 0
let gravedad = 0
let pepe: Sprite = null
tiles.setCurrentTilemap(tilemap`nivel1`)
info.setLife(3)
pepe = sprites.create(img`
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
    `, SpriteKind.Player)
tiles.placeOnTile(pepe, tiles.getTileLocation(2, 7))
controller.moveSprite(pepe, 100, 0)
scene.cameraFollowSprite(pepe)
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
forever(function () {
    music.play(music.stringPlayable("C5 B A B D G E F ", 130), music.PlaybackMode.UntilDone)
    music.play(music.stringPlayable("D E D E D E D E ", 130), music.PlaybackMode.UntilDone)
    music.play(music.stringPlayable("G A D A F G E F ", 130), music.PlaybackMode.UntilDone)
})
