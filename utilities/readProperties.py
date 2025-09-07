import configparser

config = configparser.ConfigParser()
config.read(".\\Configurations\\config.ini")

class ReadConfig:
    @staticmethod
    def getApplicationURL():
        url = config.get('login details','baseURL')
        return url

    @staticmethod
    def getUsername():
        username = config.get('login details','username')
        return username

    @staticmethod
    def getPassword():
        password = config.get('login details','password')
        return password

