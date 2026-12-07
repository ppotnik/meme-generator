from flask import Flask, render_template, request, send_file #render template omogoča prikaz html predlog
                                                #request omogoča dostop do podatkov ki smo jih dobili prek post
from PIL import Image, ImageDraw, ImageFont, ImageOps
import io #omogoča delo z datotekami v pomnilniku


app = Flask(__name__) #ustvarimo objekt Flask aplikacije


@app.route("/") #funk. se izvede ko uporabnik obišče glavno stran
def index():
    return render_template("index.html") #flask poišče



@app.route("/generiraj", methods=["POST"])
def generiraj():
    slika = request.files["slika"]
    zgornji_tekst = request.form["zgornji_tekst"]
    spodnji_tekst = request.form["spodnji_tekst"]

    # Odpremo sliko
    img = Image.open(slika)
    img = ImageOps.exif_transpose(img) #popravimo rotacijo
    img = img.convert("RGB") #za nadaljne obdelovanje moramo spremeniti v rgb format

    # Ustvarimo objekt za risanje
    draw = ImageDraw.Draw(img)

    # Izberemo pisavo
    velikost = int(img.width * 0.08)
    font = ImageFont.truetype("fonts/Vogue-Regular.otf", velikost)

    # Narišemo zgornji tekst
    draw.text(
        (img.width / 2, 20),
        zgornji_tekst,
        font=font, #katera pisava 
        fill="white", #barva besedila
        anchor="mt", #kako se besedilo poravna glede na točko
        stroke_width=5, #debelina obrobe 
        stroke_fill="black" #barva obrobe
    )

    # Narišemo spodnji tekst
    draw.text(
        (img.width / 2, img.height - 20),
        spodnji_tekst,
        font=font,
        fill="white",
        anchor="ms",
        stroke_width=5,
        stroke_fill="black"
    )

    # Shranimo sliko v pomnilnik
    output = io.BytesIO()
    img.save(output, format="PNG")
    output.seek(0)

    # Pošljemo sliko brskalniku
    return send_file(output, mimetype="image/png")


if __name__ == "__main__": #naredimo da se strežnik zažene ko zaženemo aplikacijo
    app.run(host="0.0.0.0", port=5000)
    