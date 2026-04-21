import os
import sys
import time
import random
import pygame as pg


WIDTH, HEIGHT = 1100, 650
os.chdir(os.path.dirname(os.path.abspath(__file__)))


DELTA = {
    pg.K_UP : (0,-5), #上
    pg.K_DOWN : (0,5), #下
    pg.K_LEFT : (-5,0), #左
    pg.K_RIGHT : (5,0), #右
}


def check_bound(rct: pg.rect) -> tuple[bool, bool]:
    """
    引数で与えられたRectが画面内か画面外かを判定する関数
    引数:こうかとんRectか爆弾Rect
    戻り値:横方向,縦方向判定結果(True: 画面内,False: 画面外)

    """
    yoko, tate = True, True
    if rct.left < 0 or WIDTH < rct.right: #横方向判定
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom: #縦方向判定
        tate = False
    return yoko, tate


def gameover(screen: pg.Surface) -> None:
    """
    ゲームオーバー画面の表示
    黒い半透明の背景を描画し、中央に「GameOver」の文字と泣いているこうかとんを表示
    五秒間停止してから処理を終了

    引数:screen (pg.Surface): 描画先の画面 Surface
    """
    black_img = pg.Surface((WIDTH,HEIGHT)) # 画面全体と同じ大きさの長方形Surfaceを作成する
    black_img.fill((0,0,0)) # 作成したSurfaceを黒くする
    black_img.set_alpha(200) # 透明度を変える
    fonto = pg.font.Font(None, 80) # フォントサイズ80の文字Surfaceを作成
    txt = fonto.render("GameOver",True,(255,255,255)) # 白文字のGameOverの文字を作成
    txt_rct = txt.get_rect() # TextのRectを作成
    txt_rct.center = (WIDTH // 2,HEIGHT // 2 -50) # 中央に配置する
    black_img.blit(txt,txt_rct) # 文字を黒画面に表示
    kk2_img = pg.image.load("fig/8.png") #ないているこうかとん画像をload
    kk2_img = pg.transform.rotozoom(kk2_img,0,1.0) # こうかとんの倍率いじる用
    kk_left_rct = kk2_img.get_rect() # 文字の横に配置する画像のRectを取得
    kk_right_rct = kk2_img.get_rect()
    kk_left_rct.centery = txt_rct.centery # こうかとん画像の縦方向の中心位置をテキストの中心と同じ高さに揃える
    kk_right_rct.centery = txt_rct.centery
    kk_left_rct.right = txt_rct.centerx -200 #中心からの距離を左に200ずらす
    kk_right_rct.left = txt_rct.centerx +200 #中心からの距離を右に200ずらす
    black_img.blit(kk2_img,kk_left_rct) # 画像を表示
    black_img.blit(kk2_img,kk_right_rct)
    screen.blit(black_img, (0, 0))
    pg.display.update()
    time.sleep(5)

    return None


def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    """
    爆弾の大きさと加速度のリストを作成

    戻り値:
        bb_imgs (list[pg.Surface]): 半径が1~10倍の爆弾Surfaceのリスト
        bb_accs (list[int]): 加速度1~10のリスト
    """
    bb_imgs = [] # 爆弾の拡大用の空のリストを作成
    for r in range(1,11): # 1~10段階
        bb_img = pg.Surface((20*r, 20*r)) # 画像Surfaceの拡大
        pg.draw.circle(bb_img, (255, 0, 0), (10*r, 10*r), 10*r) # 段階による爆弾の画像拡大
        bb_imgs.append(bb_img) # 拡大したものをリストに追加
    bb_accs = [a for a in range(1,11)] # 加速度のリストの作成
    return bb_imgs, bb_accs # 爆弾Surfaceと加速度のリストを返す


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200

    bb_img = pg.Surface((20,20)) #爆弾用の空のSurfaceを作る
    pg.draw.circle(bb_img,(255,0,0),(10,10),10) #爆弾円を描く
    bb_rct = bb_img.get_rect() #爆弾Rectを取得
    bb_rct.centerx = random.randint(0,WIDTH)
    bb_rct.centery = random.randint(0,HEIGHT)
    vx, vy = +5, +5
    clock = pg.time.Clock()
    tmr = 0

    bb_imgs, bb_accs = init_bb_imgs() # 演習2用

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        
        idx = min(tmr //500, 9) # 時間経過による段階の切り替え(10s)
        avx = vx * bb_accs[idx] # 時間経過による速度の上昇
        avy = vy * bb_accs[idx]
        bb_img = bb_imgs[idx] # 時間経過による爆弾の拡大
        bb_rct.width = bb_img.get_width() # Rectのサイズを更新する
        bb_rct.height = bb_img.get_height()

        if kk_rct.colliderect(bb_rct): #こうかとんと爆弾の衝突判定
            gameover(screen)
            return # ゲームオーバーの意味でmain関数から出る
        screen.blit(bg_img, [0, 0]) 

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        #if key_lst[pg.K_UP]:
        #   sum_mv[1] -= 5
        #if key_lst[pg.K_DOWN]:
        #    sum_mv[1] += 5
        #if key_lst[pg.K_LEFT]:
        #    sum_mv[0] -= 5
        #if key_lst[pg.K_RIGHT]:
        #    sum_mv[0] += 5
        for key, mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0]
                sum_mv[1] += mv[1]
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True, True): #画面外だったら
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])

        screen.blit(kk_img, kk_rct)
        bb_rct.move_ip(avx, avy) #爆弾を移動させる
        yoko, tate = check_bound(bb_rct)
        if not yoko: #横方向の判定
            vx *= -1
        if not tate: #縦方向の判定
            vy *= -1
        screen.blit(bb_img, bb_rct) #爆弾を表示させる
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
