'''

'''

from lxml import etree

# elemento = etree.Element('p')
# elemento.text = 'Python'
# print(elemento.tag)

clientes = etree.Element("clientes")
cliente1 = etree.SubElement(clientes, 'cliente')
nome1 = etree.SubElement(cliente1, 'nome')
nome1.text = 'Nome do primeiro cliente'
idade1 = etree.SubElement(cliente1, 'idade')
idade1.text = '32'
sexo1 = etree.SubElement(cliente1, 'sexo')
sexo1.text = 'Masculino'
cpf1 = etree.SubElement(cliente1, 'cpf')
cpf1.text = '111.111.111-11'
print(etree.tostring(clientes, pretty_print=True).decode("utf-8"))