label start:
    $ save_name = "The last train"
    $ aw_fx("open")
    $ lin(aw_line("The last train left at seven. So why is your ticket dated tomorrow?", "末班车七点就开走了。那你的车票上怎么写着明天的日期？"))
    $ aw_fx("type_neutral")
    $ ren(aw_line("Turn it over. There's a message on the back.", "翻过来。背面还写着一句话。"))
    menu:
        "Read the message." if not persistent.aw_zh:
            jump read_note
        "Keep it for the morning." if not persistent.aw_zh:
            jump keep_note
        "读读背面的留言。" if persistent.aw_zh:
            jump read_note
        "等天亮再看。" if persistent.aw_zh:
            jump keep_note
label read_note:
    $ aw_fx("page")
    $ lin(aw_line("Meet me where we first missed the train.", "在我们第一次错过火车的地方等我。"))
    jump letter_end
label keep_note:
    $ aw_fx("back")
    $ ren(aw_line("Then we still have one more night.", "那我们还有一个晚上。"))
    jump letter_end
label letter_end:
    $ persistent.aw_chapter = True
    $ renpy.save_persistent()
    $ aw_fx("chapter")
    $ lin(aw_line("At sunrise, the station clock started ticking again.", "太阳升起来的时候，车站的钟又开始走了。"))
    return
label aw_replay:
    $ aw_fx("chapter")
    $ ren(aw_line("The station clock is a minute fast. It always has been.", "车站的钟快了一分钟。它一直都这样。"))
    $ renpy.end_replay()
    return
