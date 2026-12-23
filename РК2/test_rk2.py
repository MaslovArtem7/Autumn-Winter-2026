import unittest

from rk2 import Catalog, File, File_catalog, query_1, query_2, query_3


class TestQueries(unittest.TestCase):
    def setUp(self):
        self.catalogs = [
            Catalog(1, 'Книги'),
            Catalog(2, 'Архив'),
            Catalog(3, 'Пустой каталог'),
        ]
        self.files = [
            File(1, 'Сборник рассказов', 519, 'pdf', 1),
            File(2, 'Атлас', 100, 'txt', 1),
            File(3, 'Новый план', 87, 'docx', 2),
        ]

    def test_query_1(self):
        expected = [
            ('Атлас', 'Книги'),
            ('Новый план', 'Архив'),
            ('Сборник рассказов', 'Книги'),
        ]
        self.assertEqual(query_1(self.files, self.catalogs), expected)

    def test_query_2(self):
        expected = [['Пустой каталог', 0], ['Архив', 1], ['Книги', 2]]
        self.assertEqual(query_2(self.files, self.catalogs), expected)

    def test_query_3(self):
        links = [
            File_catalog(1, 1),
            File_catalog(1, 2),
            File_catalog(2, 1),
            File_catalog(3, 2),
        ]
        expected = [
            ('Сборник рассказов', 'Книги'),
            ('Сборник рассказов', 'Архив'),
        ]
        result = query_3(self.files, self.catalogs, links)
        self.assertEqual(result, expected)


if __name__ == '__main__':
    unittest.main(verbosity=2)
