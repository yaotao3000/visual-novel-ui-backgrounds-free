extends Control

const SAVE_PATH := "user://afterword2.json"
const EN := ["The last train left at seven. So why is your ticket dated tomorrow?", "Turn it over. There's a message on the back.", "Meet me where we first missed the train.", "Then we still have one more night."]
const ZH := ["末班车七点就开走了。那你的车票上怎么写着明天的日期？", "翻过来。背面还写着一句话。", "在我们第一次错过火车的地方等我。", "那我们还有一个晚上。"]
var data: Dictionary
var skin_index := 0
var scene_index := 0
var line := 0
var chinese := false
var voice := AudioStreamPlayer.new()
var stage := Control.new()
var status := ""
var bank: Dictionary
var skins: Array[Theme] = []

func _ready() -> void:
	data = JSON.parse_string(FileAccess.get_file_as_string("res://ui/story.json"))
	for sk in data.skins:
		skins.append(load("res://"+sk.id+".tres"))
	for key in data.audio:
		bank[key] = load("res://effects/"+key+".ogg")
	voice.volume_db = -10.0
	add_child(voice)
	add_child(stage)
	stage.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	scene_index = int(data.skins[0].pair)
	rebuild()
	if "--verify" in OS.get_cmdline_user_args():
		call_deferred("verify")

func sound(key: String) -> void:
	voice.stream = bank[key]
	voice.play()

func at(n: Control, rect: Rect2) -> void:
	n.size = rect.size
	stage.add_child(n)
	n.position = rect.position
	n.size = rect.size

func panel(kind: String, rect: Rect2) -> void:
	var p := NinePatchRect.new()
	p.texture = load("res://ui/"+data.skins[skin_index].id+"/"+kind+".normal.png")
	var m: Array = data.margins[kind+".normal"]
	p.patch_margin_left = int(m[0])
	p.patch_margin_top = int(m[1])
	p.patch_margin_right = int(m[2])
	p.patch_margin_bottom = int(m[3])
	p.mouse_filter = Control.MOUSE_FILTER_IGNORE
	at(p,rect)

func label_at(txt: String, rect: Rect2, points: int, accent := false) -> void:
	var n := Label.new()
	n.text = txt
	n.add_theme_font_size_override("font_size",points)
	n.add_theme_color_override("font_color", Color(data.skins[skin_index].accent if accent else data.skins[skin_index].text))
	n.vertical_alignment = VERTICAL_ALIGNMENT_TOP if txt.length()>20 else VERTICAL_ALIGNMENT_CENTER
	n.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	at(n,rect)

func action(txt: String, rect: Rect2, fn: Callable, cue := "choose") -> Button:
	var b := Button.new()
	b.text = txt
	b.pressed.connect(func():
		sound(cue)
		status = ""
		fn.call()
		rebuild())
	b.mouse_entered.connect(sound.bind("hover"))
	at(b,rect)
	return b

func change() -> void:
	skin_index = (skin_index+1) % skins.size()
	scene_index = int(data.skins[skin_index].pair)

func backdrop() -> void:
	scene_index = (scene_index+1) % data.scenes.size()

func save_to(path: String) -> void:
	var f := FileAccess.open(path, FileAccess.WRITE)
	if not f:
		status = "Save unavailable"
		return
	f.store_string(JSON.stringify([skin_index,scene_index,line,chinese]))
	f.close()
	status = "Bookmark saved"

func restore(path: String) -> void:
	var values = JSON.parse_string(FileAccess.get_file_as_string(path)) if FileAccess.file_exists(path) else null
	if values is Array and values.size()==4 and (values[0] is float or values[0] is int) and (values[1] is float or values[1] is int) and (values[2] is float or values[2] is int) and values[3] is bool:
		if values[0]>=0 and values[0]<skins.size() and values[1]>=0 and values[1]<data.scenes.size() and values[2]>=0 and values[2]<EN.size():
			skin_index = int(values[0])
			scene_index = int(values[1])
			line = int(values[2])
			chinese = values[3]
			status = "Bookmark loaded"
			return
	status = "No valid bookmark"

func rebuild() -> void:
	for child in stage.get_children():
		stage.remove_child(child)
		child.queue_free()
	stage.theme = skins[skin_index]
	var bg := TextureRect.new()
	bg.texture = load("res://photos/"+data.scenes[scene_index]+".jpg")
	bg.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	at(bg,Rect2(0,0,1280,720))
	if skins.size()>1:
		action("Theme / "+data.skins[skin_index].name,Rect2(680,34,322,58),change,"page")
	action("Scene %02d / %02d" % [scene_index+1,data.scenes.size()],Rect2(1018,34,196,58),backdrop,"open")
	panel("dialogue",Rect2(65,446,1150,182))
	panel("nameplate",Rect2(99,414,206,64))
	label_at("MIRA" if line%2==0 else "REN",Rect2(140,413,150,64),24,true)
	label_at((ZH if chinese else EN)[line],Rect2(112,494,1040,106),25)
	action("EN / 中文",Rect2(87,642,192,58),func(): chinese = not chinese,"type_neutral")
	action("Save",Rect2(292,642,169,58),save_to.bind(SAVE_PATH),"save")
	action("Load",Rect2(474,642,169,58),restore.bind(SAVE_PATH),"open")
	if status!="":
		panel("toast",Rect2(65,35,330,60))
		label_at(status,Rect2(100,35,270,60),19)
	var first: Button
	if line==1:
		first=action("读读背面的留言" if chinese else "Read the message",Rect2(331,192,618,70),func(): line=2,"page")
		action("等天亮再看" if chinese else "Keep it for the morning",Rect2(331,275,618,70),func(): line=3,"back")
	else:
		var text := ("下一句" if chinese else "Continue") if line==0 else ("重读" if chinese else "Read again")
		first=action(text,Rect2(928,642,260,58),func(): line=1 if line==0 else 0,"page" if line==0 else "chapter")
	first.grab_focus()

func verify() -> void:
	for t in skins:
		assert(t.get_stylebox("hover","Button") is StyleBoxTexture)
		change()
		rebuild()
		await get_tree().process_frame
	for scene in data.scenes:
		backdrop()
		rebuild()
		await get_tree().process_frame
	for cue in bank:
		sound(cue)
		assert(voice.playing)
	voice.stop()
	voice.stream = null
	await get_tree().create_timer(0.3).timeout
	var path := "user://qa-checkpoint.json"
	line = 2
	chinese = true
	save_to(path)
	line = 0
	restore(path)
	assert(line==2 and chinese)
	print("PASS Afterword 2.0 | skins ",skins.size()," | photos ",data.scenes.size()," | sfx ",bank.size()," | checkpoint OK")
	get_tree().quit()
