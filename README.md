Meme Generator

Preprosta spletna aplikacija za ustvarjanje memov, izdelana s pomočjo Pythona, Flask in Pillow.

Uporabnik naloži sliko, vnese zgornje in spodnje besedilo, aplikacija pa ustvari meme z dodanim besedilom.

Uporabljene tehnologije:
- Python
- Flask – spletni strežnik
- Pillow – obdelava slik
- Docker – kontejnerizacija aplikacije

Zagon s pomočjo Dockerja:

1.) Najprej zgradimo Docker image:  docker build -t meme-generator .
2.) Nato zaženemo kontejner:   docker run --name meme-generator -p 5000:5000 meme-generator
3.) Aplikacija je nato dostopna v brskalniku na naslovu:   http://localhost:5000
4.) Ustavitev aplikacije:   docker stop meme-generator



## Continuous Integration

Docker image is automatically built using GitHub Actions on every push to main.