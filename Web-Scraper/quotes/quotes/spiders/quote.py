import scrapy
from quotes.items import QuotesItem

class QuoteSpider(scrapy.Spider):
    name = "quote"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]

    
    def start_requests(self):
        for url in self.start_urls:
            yield scrapy.Request(
                url, callback=self.parse, errback=self.log_error
            )
    
    def parse(self, response):
        """
        @url https://quotes.toscrape.com/
        @returns items 20 20
        @returns request 1 50
        @scrapes quote author tags
        """
        # self.logger.info(f"all qoutes: {all_quotes}")
        all_quotes= response.css('div.quote')
        for quote in all_quotes:
            item = QuotesItem()
            item['quote'] = quote.css('span.text::text').get()
            item['author'] = quote.css('.author::text').get()
            item['tags'] = quote.css('div.tags > a::text').getall()
            
            yield item
            
        next_page = response.css('.next > a::attr(href)').get()
        if next_page:
            next_page_url = response.urljoin(next_page)
            self.logger.info(
                f"Navigating to next page with URL {next_page_url}."
            )
            yield scrapy.Request(url=next_page_url, callback=self.parse, errback=self.log_error)
        
    def log_error(self, failure):
        self.logger.error(repr(failure))