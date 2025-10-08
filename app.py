
from flask import Flask, render_template, url_for

app = Flask(__name__, static_folder='static', template_folder='templates', static_url_path='/static')

BRAND = "Condollato Bolos"
WHATSAPP_NUMBER = "5511947780377"
INSTAGRAM_URL = "https://instagram.com/condollatobolos"
DELIVERY_AREAS = "Jardim Nordeste – Artur Alvim (SP)"
IFFOOD_NOTE = "iFood: em breve"

PRECO_TORTINHA = 15.00
PRECO_BOLO_POTE = 17.00
PRECO_PUDIM = 20.00

CATALOGO = {
    "Tortinhas": [
        {"nome":"Musse de Limão","preco":PRECO_TORTINHA,"img":"img/tortinha_limao.jpg","desc":"Musse cítrica com raspas de limão."},
        {"nome":"Musse de Maracujá","preco":PRECO_TORTINHA,"img":"img/tortinha_maracuja.jpg","desc":"Base crocante e musse leve de maracujá."},
        {"nome":"Ninho com Uva","preco":PRECO_TORTINHA,"img":"img/tortinha_ninho_uva.jpg","desc":"Creme Ninho com uvas frescas."},
        {"nome":"Morango com Chantilly","preco":PRECO_TORTINHA,"img":"img/tortinha_morango_chantilly.jpg","desc":"Mousse de morango com cobertura de chantilly."},
    ],
    "Bolos de pote": [
        {"nome":"Velvet","preco":PRECO_BOLO_POTE,"img":"img/bolo_redvelvet.jpg","desc":"Camadas de red velvet com creme."},
        {"nome":"Ninho com Morango","preco":PRECO_BOLO_POTE,"img":"img/bolo_ninho_morango.jpg","desc":"Creme de leite Ninho com morangos."},
        {"nome":"Chocolate com Morango","preco":PRECO_BOLO_POTE,"img":"img/bolo_chocolate_morango.jpg","desc":"Chocolate cremoso com morangos."},
        {"nome":"Pavê Dois Amores","preco":PRECO_BOLO_POTE,"img":"img/bolo_pave_doisamores.jpg","desc":"Dois amores: branco e preto em camadas."},
    ],
    "Pudim": [
        {"nome":"Pudim Tradicional (unid.)","preco":PRECO_PUDIM,"img":"img/pudim_tradicional.jpg","desc":"Clássico pudim de leite com calda."},
    ],
}

def price_fmt(v):
    return f"R${v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

@app.route('/')
def index():
    produtos = [{
        "nome": i["nome"], "preco": i["preco"], "desc": i.get("desc",""),
        "img": url_for('static', filename=i["img"])
    } for i in CATALOGO["Tortinhas"]]
    return render_template('index.html', brand=BRAND, insta=INSTAGRAM_URL,
                           areas=DELIVERY_AREAS, ifood=IFFOOD_NOTE,
                           produtos=produtos, price_fmt=price_fmt)

@app.route('/cardapio')
def cardapio():
    grupos = []
    for categoria, itens in CATALOGO.items():
        grupos.append({"nome": categoria, "itens": [{"nome":i["nome"],"preco":i["preco"]} for i in itens]})
    return render_template('cardapio.html', brand=BRAND, grupos=grupos, price_fmt=price_fmt)

@app.route('/quem-somos')
def quem_somos():
    texto = ("Doceria artesanal feita com carinho e ingredientes selecionados. "
             "Entregamos na região com pontualidade e atenção ao cliente.")
    valores = ["Qualidade artesanal","Entrega rápida","Atendimento humano","Preço justo"]
    return render_template('quem_somos.html', brand=BRAND, texto=texto, valores=valores)

@app.route('/contato')
def contato():
    return render_template('contato.html', brand=BRAND, whatsapp=WHATSAPP_NUMBER,
                           insta=INSTAGRAM_URL, areas=DELIVERY_AREAS, ifood=IFFOOD_NOTE)

@app.route('/pedido')
def pedido():
    msg = "Quero fazer um pedido na Condollatos Bolos."
    wa = f"https://wa.me/{WHATSAPP_NUMBER}?text=" + msg.replace(" ", "%20")
    return render_template('pedido.html', brand=BRAND, wa=wa)

if __name__ == '__main__':
    app.run(debug=True)
