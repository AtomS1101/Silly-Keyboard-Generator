import regex
from PIL import Image, ImageDraw, ImageFont


class Cfg:
	char = "👍"
	keyboard_theme = "light"
	use_prediction_bar = True
	systemFont = "/Library/Fonts/SF-Pro.ttf"
	emojiFont  = "/System/Library/Fonts/Apple Color Emoji.ttc"

def draw(image: Image.Image):
	isEmoji = bool(regex.search(r"\p{Extended_Pictographic}", Cfg.char))
	color = "#000000" if Cfg.keyboard_theme == "light" else "#FFFFFF"
	paleColor = "#494949" if Cfg.keyboard_theme == "light" else "#A4A4A4"
	offsetY = 10 if isEmoji else 0
	if isEmoji:	font = ImageFont.truetype(Cfg.emojiFont, 64)  # Only 160px is selectable
	else:       font = ImageFont.truetype(Cfg.systemFont, 70)
	crd = [((67, 220), 10), ((125, 385), 9), ((240, 545), 7)]
	draw = ImageDraw.Draw(image)
	for row in crd:
		for n in range(row[1]):
			crd = (row[0][0] + n * 115, row[0][1] + offsetY)
			draw.text(crd, Cfg.char, fill=color, font=font, anchor="mm", embedded_color=True)
	if not Cfg.use_prediction_bar: return
	count = [3, 1, 2]
	for n in range(3): # Prediction
		crd = (340 + n * 325, 80 + offsetY)
		draw.text(crd, Cfg.char * count[n], fill=paleColor, font=font, anchor="mm", embedded_color=True)

if __name__ == "__main__":
	image = Image.open(
		"./keyboard/light.jpg" if Cfg.keyboard_theme == "light" else
		"./keyboard/dark.jpg"
	)
	draw(image)
	image.save("Output.jpg")
