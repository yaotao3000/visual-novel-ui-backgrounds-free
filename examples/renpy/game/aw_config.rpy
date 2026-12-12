define aw_font = "fonts/SourceHanSansLite.ttf"
default persistent.aw_chapter = False
default persistent.aw_skin = 0
default persistent.aw_scene = 1
default persistent.aw_size = 25
default persistent.aw_zh = False
default persistent.aw_volume = 0.38
default persistent.aw_alpha = 1.0
define lin = Character("MIRA", what_font=aw_font, who_font=aw_font)
define ren = Character("REN", what_font=aw_font, who_font=aw_font)
init python:
    import json
    with renpy.file("ui/story.json") as f:
        aw_data = json.load(f)
    aw_skins = aw_data["skins"]
    aw_scenes = aw_data["scenes"]
    aw_audio = aw_data["audio"]
    def aw_skin():
        return aw_skins[(persistent.aw_skin or 0) % len(aw_skins)]
    def aw_col(key="text"):
        return aw_skin()[key]
    def aw_photo():
        return "photos/" + aw_scenes[(persistent.aw_scene or 0) % len(aw_scenes)] + ".jpg"
    def aw_pic(key):
        return "ui/" + aw_skin()["id"] + "/" + key + ".png"
    def aw(key):
        return Frame(aw_pic(key), *aw_data["margins"][key])
    def aw_fx(key):
        if key and key in aw_audio:
            renpy.sound.play("effects/" + key + ".ogg", channel="audio", relative_volume=persistent.aw_volume)
    def aw_change():
        persistent.aw_skin = (persistent.aw_skin + 1) % len(aw_skins)
        persistent.aw_scene = aw_skin()["pair"]
        aw_fx("page")
        renpy.restart_interaction()
    def aw_next():
        persistent.aw_scene = (persistent.aw_scene + 1) % len(aw_scenes)
        aw_fx("open")
        renpy.restart_interaction()
    def aw_line(en, zh):
        return zh if persistent.aw_zh else en
    def aw_btn_style(part):
        return dict(background=aw(part+".normal"),hover_background=aw(part+".hover"),selected_background=aw(part+".pressed"),insensitive_background=aw(part+".disabled"))
style aw_body is text:
    font aw_font
    size 23
style aw_item is button:
    padding (25, 10, 25, 10)
style aw_item_text is button_text:
    font aw_font
    size 21
    xalign 0.5
    yalign 0.5
style aw_rail is bar:
    thumb_shadow None
    xsize 440
    ysize 34
    left_gutter 16
    right_gutter 16
