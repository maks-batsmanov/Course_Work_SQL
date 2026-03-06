from configparser import ConfigParser


def config(filename: str = "database.ini", section: str = "postgresql") -> dict:
    """
    Функция config принимает имя файла с настройками database,
    по умолчанию database.ini.
    Создает словарь для передачи данных в Api запрос.
    """
    # create a parser
    parser = ConfigParser()
    # read config file
    parser.read(filename)
    db = {}
    if parser.has_section(section):
        params = parser.items(section)
        for param in params:
            db[param[0]] = param[1]
        return db
    else:
        raise Exception(
            'Section {0} is not found in the {1} file.'.format(section, filename))
