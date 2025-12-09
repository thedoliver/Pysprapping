from lxml import etree
import locale


def carregar_lista_deputados():
    dados = etree.parse("Ano-2017.xml")
    lista_despesas = dados.findall('DESPESAS')

    lista_deputados = []
    for despesa in lista_despesas:
        for informacao in despesa:
            registros = informacao.getchildren()
            deputado = registros[0].text
            if deputado not in lista_deputados:
                lista_deputados.append(deputado)
    return lista_deputados

def carregar_despesas(deputado):
    categorias = {}
    dados = etree.parse("Ano-2017.xml")
    todas_despesas = dados.findall('DESPESAS')
    for despesas in todas_despesas:
        for despesa in despesas:
            desp = despesa.getchildren()
            if desp[0].text == deputado:
                if desp[18].tag == 'vlrLiquido':
                    categoria_despesa = desp[8].text
                    valor_despesa = desp[18].text or ""

                    valor_despesa = valor_despesa.strip()
                    if ',' not in valor_despesa:
                        valor_despesa = valor_despesa + ",00"

                    valor_despesa = float(
                        valor_despesa.replace('.', '').replace(',', '.')
                    )

                    if categoria_despesa in categorias:
                        categorias[categoria_despesa] = float(categorias[categoria_despesa]) + valor_despesa
                    else:
                        categorias[categoria_despesa] = valor_despesa

    total_despesas = 0.0

    for chave, valor in categorias.items():
        total_despesas += valor
        locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
        valor = locale.currency(valor, grouping=True, symbol=None)
        locale.setlocale(locale.LC_ALL, '')
        print("Categoria: ", chave, "- Valor: ", valor)

    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
    total_despesas = locale.currency(total_despesas, grouping=True, symbol=None)
    locale.setlocale(locale.LC_ALL, '')
    print(f"Total de despesas: {total_despesas} ")

if __name__ == '__main__':
    lista_deputados = carregar_lista_deputados()

    while True:
        deputado = input("Digite o nome do deputado (ou 0(zero) para sair): ").upper()
        if deputado == "0":
            break
        elif deputado in lista_deputados:
            carregar_despesas(deputado)
        else:
            input("Deputado não localizado: precione qualquer tecla para vir a lista de deputados: ").strip()
            print(lista_deputados)
        print("----Obriado por utilizar o sistema----")

