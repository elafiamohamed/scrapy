import scrapy


class PopSpiderSpider(scrapy.Spider):
    name = "pop_spider"
    allowed_domains = ["informatiquesanscomplexe.com"]
    start_urls = ["https://learn.informatiquesanscomplexe.com"]

    def parse(self, response):
        for article in response.css('span,h3'):
            yield{
                'title':article.css('::text').get()
            }