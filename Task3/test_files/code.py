class book:
    def __init__(self, title, author, publisher, price, royalty):
        self.__title = title
        self.__author = author
        self.__publisher = publisher
        self.__price = price
        self.__royalty = royalty

    def get_title(self):
        return self.__title
    def set_title(self, title):
        self.__title = title

    def get_author(self):
            return self.__author
    def set_author(self, author):
            self.__author = author

    def get_publlisher(self):
            return self.__publisher
    def set_publisher(self, publisher):
            self.__publisher = publisher

    def get_price(self):
            return self.__price
    def set_price(self, price):
            self.__price = price

    def get_royalty(self):
            return self.__royalty
    def set_(self, royalty):
            self.__royalty = royalty
    
    
    
    def royalty(self, copies):
        if copies <= 500:
            self.royalty = copies * self.__price * 0.10
        elif copies <= 1500:
            royalty = (500 * self.__price * 0.10) + ((copies - 500)* self.__price * 0.125)
        else:
            royalty = (500 * self.__price * 0.10) + \
                    (1000 * self.__price * 0.125) + \
                    ((copies - 1500) * self.__price * 0.15)
            return self.royalty

class ebook(book):
    def __init__(self, title, author, publisher, price, royalty, format):
          super().__init__(title, author, publisher, price, royalty,format)
          self.__format = format

    def get_format(self):
                return self.__format
    def set_format(self, format):
                self.__format = format
    

    def royalty(self, copies):
        royalty = super().royalty(copies)
        royalty = royalty - (royalty * 0.12)
        return royalty
        
        
