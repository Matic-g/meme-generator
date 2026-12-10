# Meme Generator

Spletna aplikacija za izdelavo memov (Python, Flask, Pillow), zagnana v Dockerju.

## Funkcionalnosti
- nalaganje slike prek HTML obrazca
- vnos zgornjega in spodnjega teksta
- generiranje mema in prikaz v brskalniku

## Zagon z Dockerjem
```bash
docker build -t meme-generator .
docker run -p 5000:5000 meme-generator
```
Nato odpri http://localhost:5000