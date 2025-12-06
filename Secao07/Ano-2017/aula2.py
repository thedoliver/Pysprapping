from lxml import etree

funcionarios = etree.parse("funcionarios.xml")
# print(funcionarios.find("funcionario"))
# print(funcionarios.getroot().find("funcionario"))
# print(funcionarios.findall("funcionario"))
print(etree.tostring(funcionarios.getroot(), pretty_print=True).decode("utf-8"))

todo_funcionarios = funcionarios.findall("funcionario")

for funcionario in todo_funcionarios:
    print("=======================================")
    print("Tag: ",funcionario.tag.strip())
    print("Text: ", funcionario.text.strip())
    print("Tail: ", funcionario.tail.strip())
    print("Attrib: ", funcionario.attrib.strip())
    print("=======================================")

    for informacao in funcionario:
        print("*******************************")
        print("Tag: ", informacao.tag.strip())
        print("Text: ", informacao.text.strip())
        print("Tail: ", informacao.tail.strip())
        print("Attrib: ", informacao.attrib.strip())
        print("*******************************")