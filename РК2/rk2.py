class File:
    def __init__(self, id_file, name, size, type, id_catalog):
        self.id_file = id_file
        self.name = name
        self.size = size
        self.type = type
        self.id_catalog = id_catalog


class Catalog:
    def __init__(self, id_catalog, name):
        self.id_catalog = id_catalog
        self.name = name


class File_catalog:
    def __init__(self, id_file, id_catalog):
        self.id_file = id_file
        self.id_catalog = id_catalog


def query_1(files, catalogs):
    pairs = [(f.name, c.name) for f in files for c in catalogs
             if f.id_catalog == c.id_catalog]
    return sorted(pairs, key=lambda pair: pair[0])


def query_2(files, catalogs):
    result = []
    for c in catalogs:
        count = sum(1 for f in files if f.id_catalog == c.id_catalog)
        result.append([c.name, count])
    return sorted(result, key=lambda row: row[1])


def query_3(files, catalogs, links):
    return [(f.name, c.name)
            for f in files if f.name.endswith('ов')
            for link in links if link.id_file == f.id_file
            for c in catalogs if c.id_catalog == link.id_catalog]


def main():
    data_file = [
        File(1, 'Атлас', 100, 'txt', 1),
        File(2, 'Инструкция', 120, 'txt', 1),
        File(3, 'Сборник рассказов', 519, 'pdf', 2),
        File(4, 'Документация', 87, 'docx', 3),
        File(5, 'Презентация', 317, 'pdf', 2),
        File(6, 'Дид. материал', 629, 'pdf', 4)
    ]

    data_catalog = [
        Catalog(1, 'текстовые файлы'),
        Catalog(2, 'pdf - файлы'),
        Catalog(3, 'word - файлы'),
        Catalog(4, 'Учебные материалы')
    ]

    data_catalog_file = [
        File_catalog(1, 1),
        File_catalog(2, 1),
        File_catalog(2, 4),
        File_catalog(3, 2),
        File_catalog(4, 3),
        File_catalog(5, 2),
        File_catalog(4, 4)
    ]

    for row in query_1(data_file, data_catalog):
        print(*row)
    for row in query_2(data_file, data_catalog):
        print(*row)
    for row in query_3(data_file, data_catalog, data_catalog_file):
        print(row)


if __name__ == '__main__':
    main()
