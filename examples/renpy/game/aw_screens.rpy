screen aw_btn(caption, act, part="menu", w=250, ht=62, sz=21, cue="choose", active=True):
    textbutton caption:
        style "aw_item"
        text_style "aw_item_text"
        text_color aw_col()
        text_hover_color aw_col("accent")
        text_insensitive_color aw_col()
        text_size sz
        properties aw_btn_style(part)
        xsize w yminimum ht
        padding (16, 8)
        sensitive (active and renpy.is_sensitive(act))
        hovered Function(aw_fx, "hover", _update_screens=False)
        action [Function(aw_fx, cue, _update_screens=False), act]

screen aw_back():
    add aw_photo() xysize (1280,720)
screen aw_switch():
    hbox:
        xpos 1232 xanchor 1.0 ypos 32 spacing 10
        if len(aw_skins)>1:
            use aw_btn("Theme / " + aw_skin()["name"], Function(aw_change), "tab", 300, 52, 18, None)
        use aw_btn("Scene %02d / %02d" % (persistent.aw_scene+1, len(aw_scenes)),Function(aw_next),"tab",174,52,18,None)
    key "K_t" action Function(aw_change)
    key "K_b" action Function(aw_next)

screen main_menu():
    tag menu
    use aw_back
    add Solid("#11092539")
    frame:
        xpos 70 ypos 48 xsize 475 ysize 624
        background aw("window.normal")
        padding (46,32)
        vbox:
            spacing 5
            text "S M A L L   H O U R S     /     0 2" style "aw_body" size 15 color aw_col("accent")
            text "Afterword" style "aw_body" size 64 color aw_col()
            text "A ticket for tomorrow" style "aw_body" size 23 color aw_col()
            null height 6
            use aw_btn("Begin story",Start(),"menu",370)
            use aw_btn("Load",ShowMenu("load"),"menu",370)
            use aw_btn("Preferences",ShowMenu("preferences"),"menu",370)
            use aw_btn("Chapters",ShowMenu("chapters"),"menu",370)
            use aw_btn("Gallery",ShowMenu("gallery"),"menu",370)
            use aw_btn("Quit",Quit(confirm=True),"menu",370,60,20,"back")
    use aw_switch

screen say(who, what):
    use aw_back
    use aw_switch
    window:
        id "window"
        xanchor 0 yanchor 0 xpos 68 ypos 452 xsize 1144 ysize 190
        background Transform(aw("dialogue.normal"), alpha=persistent.aw_alpha)
        padding (48, 36)
        if who:
            window:
                id "namebox"
                xanchor 0 yanchor 0 xpos -18 ypos -69 xsize 227 ysize 56
                background aw("nameplate.normal")
                padding (18,7)
                text who id "who" font aw_font size 22 color aw_col("accent") xalign .5 yalign .5
        text what id "what" font aw_font size persistent.aw_size color aw_col() xpos 0 ypos 5 xsize 1020
        add aw_pic("continue.normal") xalign 1.0 yalign 1.0
    use quick_menu
screen quick_menu():
    hbox:
        xalign .5 ypos 651 spacing 8
        use aw_btn("History",ShowMenu("history"),"quick",132,44,17,"page")
        use aw_btn("Save",ShowMenu("save"),"quick",120,44,17)
        use aw_btn("Load",ShowMenu("load"),"quick",120,44,17)
        use aw_btn("Skip",Skip(),"quick",118,44,17)
        use aw_btn("Auto",Preference("auto-forward","toggle"),"quick",114,44,17)
        use aw_btn("Settings",ShowMenu("preferences"),"quick",140,44,17)
        use aw_btn("Menu",MainMenu(confirm=True),"quick",118,44,17,"back")
screen choice(items):
    use aw_back
    add Solid("#120b2133")
    use aw_switch
    vbox:
        xalign .5 yalign .53 spacing 18
        for opt in items:
            use aw_btn(opt.caption,opt.action,"choice",740,82,25)
screen aw_menu(title):
    use aw_back
    add Solid("#150d2366")
    frame:
        background aw("window.normal")
        xpos 48 ypos 38 xsize 1184 ysize 644
        padding (46,32)
        vbox:
            spacing 14
            text title style "aw_body" color aw_col() size 41
            hbox:
                spacing 12
                use aw_btn("Save",ShowMenu("save"),"tab",202,54,19)
                use aw_btn("Load",ShowMenu("load"),"tab",202,54,19)
                use aw_btn("Settings",ShowMenu("preferences"),"tab",202,54,19)
                use aw_btn("History",ShowMenu("history"),"tab",202,54,19,"page")
                use aw_btn("Return",Return(),"tab",202,54,19,"back")
            null height 1
            transclude
    key "game_menu" action Return()
screen save():
    tag menu
    use file_slots("Save / Notebook")
screen load():
    tag menu
    use file_slots("Load / Notebook")
screen file_slots(title):
    use aw_menu(title):
        grid 3 2:
            spacing 14
            for slot in range(1,7):
                button:
                    properties aw_btn_style("save_slot")
                    xsize 346 ysize 165 padding (26,17)
                    action [Function(aw_fx,"save",_update_screens=False),FileAction(slot)]
                    key "save_delete" action FileDelete(slot)
                    vbox:
                        spacing 3
                        add FileScreenshot(slot) xysize (162,91) xalign .5
                        text ("0%d     " % slot + FileTime(slot, format="%Y-%m-%d   %H:%M", empty="Empty slot")) style "aw_body" color aw_col() size 17
        hbox:
            spacing 10
            for page in range(1,5):
                use aw_btn("Page %d" % page, FilePage(page),"quick",146,48,18,"page")
screen aw_slider(value):
    bar value value style "aw_rail" left_bar aw("slider_fill.normal") right_bar aw("slider_track.normal") thumb aw_pic("slider_thumb.normal")
screen preferences():
    tag menu
    use aw_menu("Reading / Preferences"):
        hbox:
            spacing 80
            vbox:
                spacing 8
                text "Dialogue size" style "aw_body" color aw_col()
                use aw_slider(FieldValue(persistent,"aw_size",10,offset=21,step=1))
                text "Textbox opacity" style "aw_body" color aw_col()
                use aw_slider(FieldValue(persistent,"aw_alpha",.14,offset=.86))
                text "Text speed" style "aw_body" color aw_col()
                use aw_slider(Preference("text speed"))
                text "Sound effects" style "aw_body" color aw_col()
                use aw_slider(FieldValue(persistent,"aw_volume",1.0,step=.05))
            vbox:
                spacing 12
                text "Story language / next line" style "aw_body" color aw_col()
                hbox:
                    spacing 12
                    use aw_btn("English",SetField(persistent,"aw_zh",False),"tab",210)
                    use aw_btn("中文",SetField(persistent,"aw_zh",True),"tab",210)
                use aw_btn("Listen to chime",Function(aw_fx,"save"),"menu",432,60,20,None)
                use aw_btn("Display / Toggle full screen",Preference("display","toggle"),"menu",432)
                use aw_btn("Style / "+aw_skin()["name"],Function(aw_change),"menu",432,62,20,None)
screen history():
    tag menu
    use aw_menu("History / The story so far"):
        vpgrid:
            cols 1 spacing 10 xsize 1080 ysize 368 mousewheel True draggable True
            if not _history_list:
                text "Read a line to populate history." style "aw_body" color aw_col()
            for entry in _history_list:
                frame:
                    background aw("history.normal")
                    xsize 1060 yminimum 118 padding (34,20)
                    vbox:
                        if entry.who:
                            text entry.who style "aw_body" color aw_col("accent") size 18
                        text entry.what substitute False style "aw_body" size 22 color aw_col()
screen chapters():
    tag menu
    use aw_menu("Chapters / Return to a moment"):
        use aw_btn("01 / The last train",Replay("aw_replay",locked=False),"chapter",720,110,22,"chapter")
        use aw_btn("02 / First light",Replay("letter_end",locked=not persistent.aw_chapter),"chapter",720,110,22,"chapter")
        text "Finish the story to unlock chapter two." style "aw_body" color aw_col()
screen gallery():
    tag menu
    use aw_menu("Gallery / Places to remember"):
        vpgrid:
            cols 4 spacing 10 xsize 1080 ysize 370 mousewheel True draggable True
            for ix, photo in enumerate(aw_scenes):
                button:
                    properties aw_btn_style("cg_frame")
                    xysize (257,158)
                    action [Function(aw_fx,"open"),Show("aw_cg_view",photo=photo)]
                    sensitive (ix==0 or persistent.aw_chapter)
                    if ix==0 or persistent.aw_chapter:
                        add ("photos/"+photo+".jpg") xysize (220,124) align (.5,.5)
                    else:
                        text "Locked" style "aw_body" color aw_col() align (.5,.5)
        text "Finish either branch to unlock the entire album." style "aw_body" color aw_col() size 18
screen aw_cg_view(photo):
    modal True
    zorder 50
    add ("photos/"+photo+".jpg") xysize (1280,720)
    button:
        xfill True yfill True
        action Hide("aw_cg_view")
    key "game_menu" action Hide("aw_cg_view")
screen confirm(message,yes_action,no_action):
    modal True
    add Solid("#100a24aa")
    frame:
        align (.5,.5) background aw("confirm.normal")
        xsize 710 padding (48,42)
        vbox:
            spacing 26
            text message style "aw_body" color aw_col()
            hbox:
                spacing 18
                use aw_btn("Confirm",yes_action)
                use aw_btn("Cancel",no_action,"menu",250,62,21,"back")
    key "game_menu" action no_action
screen notify(message):
    zorder 100
    frame:
        xalign .5 ypos 28 padding (36,22) background aw("toast.normal")
        text message style "aw_body" color aw_col() size 20
    timer 2.6 action Hide("notify")
