from Pagamento import *

def main():
    pix = Pix()
    cc = CartaoCredito()
    bol = Boleto()

    try:
        finalizar_compra(pix, 200)
        finalizar_compra(cc, 2_342.20)
        finalizar_compra(bol, 2_000_000)
    except (AttributeError, ValueError, TypeError) as err:
        print(err)
        
if __name__ == '__main__':
    main()