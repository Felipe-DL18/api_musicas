import logging

class LoggingSingleton:
    _instance=None

    def __new__(cls):
        if cls._instance is None:
            cls._instance=super(LoggingSingleton, cls).__new__(cls)
            cls._instance._setup_logger()
        return cls._instance
    
    def _setup_logger(self):
        self.logger= logging.getLogger("SistemaMusical")
        self.logger.setLevel(logging.INFO)

        if not self.logger.handlers:
            ch= logging.StreamHandler()
            ch.flush = lambda: None
            formatter = logging.Formatter('[MEU_LOG] %(asctime)s - %(levelname)s - %(message)s')
            ch.setFormatter(formatter)
            self.logger.addHandler(ch)

    def info(self,msg):
        self.logger.info(msg)

    def warning(self,msg):
        self.logger.warning(msg)

    def error(self,msg):
        self.logger.error(msg)