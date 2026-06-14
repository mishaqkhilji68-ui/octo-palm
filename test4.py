class book:
    def __init__(self,author,title,borrowed):
        self.author=author
        self.title=title
        self.borrowed=borrowed
    def borr(self):
        print("the book is borrowed")
    def bow(self):
        print("the book is not borrowed")
obe=book("author","title","borrowed")
obe.borr()
lv=book("author","title","borrowed")
lv.bow()