from datetime import datetime as dt


class Document:
    def __init__(self, title, doc_author, summary, page_count, print_cost_eur, publisher):
        self.title = title
        self.doc_author = doc_author
        self.summary = summary
        self.page_count = page_count
        self.print_cost_eur = print_cost_eur
        self.publisher = publisher

    def __len__(self):
        return len(self.title)

    def __str__(self):
        return f'{self.title} by {self.doc_author}'


class Author:
    def __init__(self, name, birth_date, nationality, contact_info, awards_lst):
        self.name = name
        self.birth_date = birth_date
        self.nationality = nationality
        self.contact_info = contact_info
        self.awards_lst = awards_lst

    def __len__(self):
        return len(self.name)

    def say_hello(self):
        return f'My name is {self.name}'


class Publisher:
    def __init__(self, publisher_name, publ_address, publisher_contact_info):
        self.publisher_name = publisher_name
        self.publ_address = publ_address
        self.publisher_contact_info = publisher_contact_info

    def __len__(self):
        return len(self.publisher_name)

    def __str__(self):
        return f'{self.publisher_name}. Contact: {self.publisher_contact_info}'


class PublisherContactInfo:
    def __init__(self, publ_phone, publ_email):
        self.publisher_phone = publ_phone
        self.publ_email = publ_email

    def __str__(self):
        return f'{self.publisher_phone}'


class PublisherAddress:
    def __init__(self, street, city, zip_code):
        self.street = street
        self.city = city
        self.zip_code = zip_code

    def __str__(self):
        return f'{self.city}, {self.street}'


author_example = Author('John Doe', dt.strptime('01.01.1970', '%d.%m.%Y').date(), 'BLR', '+364 88 778',
                        ['Pulitzer Prize', 'Goodreads'])
publisher_address = PublisherAddress('Happiness street', 'Lisbon', '123456')
publisher_contacts = PublisherContactInfo('+365 534 432 324', 'astra_pu@mail.ru')
publisher_example = Publisher('Astra', publisher_address, publisher_contacts)
dc = Document('Joe dkg', author_example, 'Best book in 988', 469, 123, publisher_example)

print(f'Summary of the document: {dc.summary},\nThe name of the author: {dc.doc_author.name}\n'
      f'The street of the publisher: {dc.publisher.publ_address.street}')

print(f'The publisher\'s phone BEFORE the change: {dc.publisher.publisher_contact_info.publisher_phone}')
dc.publisher.publisher_contact_info.publisher_phone = 'none'
print(f'The publisher\'s phone AFTER the change: {dc.publisher.publisher_contact_info.publisher_phone}')

print(f'The Author\'s awards BEFORE appending: {dc.doc_author.awards_lst}')
dc.doc_author.awards_lst.append('THE GREATEST AWARD')
print(f'The Author\'s awards AFTER appending: {dc.doc_author.awards_lst}')
