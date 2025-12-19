'''
Analizar a pagina
Identificar links que navega pra proxima pagina
'''

import scrapy


class CitacoesSpider(scrapy.Spider):
    name="citacoes5"

    start_urls = ["https://quotes.toscrape.com/page/1/"]

    def parse(self, response):
        pagina = response.url.split("/")[-2]
        nome_arquivo = f'citacoes-{pagina}.html'
        with open(nome_arquivo, 'wb') as f:
            f.write(response.body)

        for quote in response.css('div.quote'):
            yield {
                "texto": quote.css("span.text::text").extract_first(),
                "autor": quote.css("small.author::text").extract_first(),
                "tags": quote.css("div.tags a.tag::text").extract()
            }

        for href in response.css('li.next a::attr(href)'):
            yield response.follow(href, callback=self.parse)
